#!/usr/bin/env python3
"""
Batch Image Caption Processor
Process multiple images and generate captions in batch mode.
"""

import os
import json
import logging
from pathlib import Path
from typing import List, Dict, Any
import torch
from transformers import BlipProcessor, BlipForConditionalGeneration
from PIL import Image
import argparse

# Configure logging with lazy % formatting
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class BatchCaptionProcessor:
    """Batch processor for image caption generation"""
    
    def __init__(self, model_name: str = "Salesforce/blip-image-captioning-base"):
        """Initialize the batch processor"""
        self.model_name = model_name
        self.processor = None
        self.model = None
        self.supported_formats = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff'}
    
    def load_model(self) -> bool:
        """Load the BLIP model and processor"""
        try:
            logger.info("Loading BLIP model: %s", self.model_name)
            self.processor = BlipProcessor.from_pretrained(self.model_name)
            self.model = BlipForConditionalGeneration.from_pretrained(self.model_name)
            logger.info("Model loaded successfully")
            return True
        except Exception as e:
            logger.error("Failed to load model: %s", str(e))
            return False
    
    def is_valid_image(self, file_path: str) -> bool:
        """Check if file is a valid image"""
        path = Path(file_path)
        return path.suffix.lower() in self.supported_formats and path.is_file()
    
    def generate_caption(self, image_path: str) -> str:
        """Generate caption for a single image"""
        try:
            # Load image
            image = Image.open(image_path)
            
            # Preprocess image
            inputs = self.processor(image, return_tensors="pt")
            
            # Generate caption
            with torch.no_grad():
                out = self.model.generate(**inputs, max_length=50, num_beams=5)
                caption = self.processor.decode(out[0], skip_special_tokens=True)
            
            logger.info("Generated caption for %s: %s", image_path, caption)
            return caption
            
        except Exception as e:
            logger.error("Error processing %s: %s", image_path, str(e))
            return f"Error: {str(e)}"
    
    def process_directory(self, input_dir: str, output_file: str = None) -> Dict[str, Any]:
        """Process all images in a directory"""
        if not self.load_model():
            return {"error": "Failed to load model"}
        
        input_path = Path(input_dir)
        if not input_path.exists() or not input_path.is_dir():
            return {"error": f"Invalid directory: {input_dir}"}
        
        # Find all image files
        image_files = []
        for file_path in input_path.rglob("*"):
            if self.is_valid_image(str(file_path)):
                image_files.append(str(file_path))
        
        if not image_files:
            return {"error": f"No valid images found in {input_dir}"}
        
        logger.info("Found %d images to process", len(image_files))
        
        # Process images
        results = {
            "input_directory": input_dir,
            "total_images": len(image_files),
            "processed_images": 0,
            "failed_images": 0,
            "captions": {}
        }
        
        for i, image_path in enumerate(image_files, 1):
            logger.info("Processing image %d/%d: %s", i, len(image_files), image_path)
            
            try:
                caption = self.generate_caption(image_path)
                if not caption.startswith("Error:"):
                    results["captions"][image_path] = caption
                    results["processed_images"] += 1
                else:
                    results["failed_images"] += 1
            except Exception as e:
                logger.error("Unexpected error processing %s: %s", image_path, str(e))
                results["failed_images"] += 1
        
        # Save results
        if output_file:
            self.save_results(results, output_file)
        
        return results
    
    def process_file_list(self, image_files: List[str], output_file: str = None) -> Dict[str, Any]:
        """Process a list of image files"""
        if not self.load_model():
            return {"error": "Failed to load model"}
        
        # Validate files
        valid_files = [f for f in image_files if self.is_valid_image(f)]
        if not valid_files:
            return {"error": "No valid image files provided"}
        
        logger.info("Processing %d images from file list", len(valid_files))
        
        # Process images
        results = {
            "input_files": image_files,
            "valid_files": valid_files,
            "total_images": len(valid_files),
            "processed_images": 0,
            "failed_images": 0,
            "captions": {}
        }
        
        for i, image_path in enumerate(valid_files, 1):
            logger.info("Processing image %d/%d: %s", i, len(valid_files), image_path)
            
            try:
                caption = self.generate_caption(image_path)
                if not caption.startswith("Error:"):
                    results["captions"][image_path] = caption
                    results["processed_images"] += 1
                else:
                    results["failed_images"] += 1
            except Exception as e:
                logger.error("Unexpected error processing %s: %s", image_path, str(e))
                results["failed_images"] += 1
        
        # Save results
        if output_file:
            self.save_results(results, output_file)
        
        return results
    
    def save_results(self, results: Dict[str, Any], output_file: str):
        """Save results to JSON file"""
        try:
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(results, f, indent=2, ensure_ascii=False)
            logger.info("Results saved to %s", output_file)
        except Exception as e:
            logger.error("Failed to save results: %s", str(e))
    
    def create_summary_report(self, results: Dict[str, Any]) -> str:
        """Create a human-readable summary report"""
        if "error" in results:
            return f"❌ Error: {results['error']}"
        
        report = []
        report.append("📊 BATCH PROCESSING SUMMARY")
        report.append("=" * 40)
        report.append(f"📁 Input: {results.get('input_directory', 'File list')}")
        report.append(f"🖼️  Total images: {results['total_images']}")
        report.append(f"✅ Processed: {results['processed_images']}")
        report.append(f"❌ Failed: {results['failed_images']}")
        report.append(f"📈 Success rate: {(results['processed_images']/results['total_images']*100):.1f}%")
        
        if results['captions']:
            report.append("\n📝 GENERATED CAPTIONS:")
            report.append("-" * 30)
            for image_path, caption in results['captions'].items():
                filename = Path(image_path).name
                report.append(f"🖼️  {filename}:")
                report.append(f"   {caption}")
                report.append("")
        
        return "\n".join(report)

def main():
    """Main function for command-line usage"""
    parser = argparse.ArgumentParser(description="Batch Image Caption Processor")
    parser.add_argument("input", help="Input directory or file list")
    parser.add_argument("-o", "--output", help="Output JSON file")
    parser.add_argument("--files", action="store_true", help="Treat input as a list of files (one per line)")
    
    args = parser.parse_args()
    
    processor = BatchCaptionProcessor()
    
    if args.files:
        # Read file list from input file
        try:
            with open(args.input, 'r') as f:
                image_files = [line.strip() for line in f if line.strip()]
            results = processor.process_file_list(image_files, args.output)
        except FileNotFoundError:
            logger.error("File list not found: %s", args.input)
            return
    else:
        # Treat input as directory
        results = processor.process_directory(args.input, args.output)
    
    # Print summary
    summary = processor.create_summary_report(results)
    print(summary)

if __name__ == "__main__":
    main()
