#!/usr/bin/env python3
"""
Test script for the Image Caption Generator
This script tests the core functionality without requiring actual images.
"""

import unittest
from unittest.mock import Mock, patch, MagicMock
import torch
import sys
import os

# Add the current directory to the path so we can import our modules
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import the functions we want to test
from app import create_social_captions, generate_image_caption, load_blip_model

class TestImageCaptionGenerator(unittest.TestCase):
    """Test cases for the Image Caption Generator"""
    
    def test_create_social_captions_basic(self):
        """Test social caption creation with basic input"""
        base_caption = "A beautiful sunset"
        captions = create_social_captions(base_caption)
        
        # Check that all expected tones are present
        expected_tones = ["Funny", "Professional", "Catchy"]
        for tone in expected_tones:
            self.assertIn(tone, captions)
            self.assertEqual(len(captions[tone]), 5)  # 5 options per tone
        
        # Check that the base caption is used in the generated captions
        funny_captions = captions["Funny"]
        self.assertTrue(any("sunset" in caption.lower() for caption in funny_captions))
    
    def test_create_social_captions_with_product(self):
        """Test social caption creation with product name"""
        base_caption = "A delicious coffee"
        product_name = "Premium Blend"
        captions = create_social_captions(base_caption, product_name=product_name)
        
        # Check that product-focused captions are generated
        self.assertIn("Product-Focused", captions)
        self.assertEqual(len(captions["Product-Focused"]), 5)
        
        # Check that product name appears in product captions
        product_captions = captions["Product-Focused"]
        self.assertTrue(all("Premium Blend" in caption for caption in product_captions))
    
    def test_create_social_captions_with_event(self):
        """Test social caption creation with event name"""
        base_caption = "A festive celebration"
        event_name = "Summer Sale 2024"
        captions = create_social_captions(base_caption, event_name=event_name)
        
        # Check that event-focused captions are generated
        self.assertIn("Event-Focused", captions)
        self.assertEqual(len(captions["Event-Focused"]), 5)
        
        # Check that event name appears in event captions
        event_captions = captions["Event-Focused"]
        self.assertTrue(all("Summer Sale 2024" in caption for caption in event_captions))
    
    def test_create_social_captions_with_both(self):
        """Test social caption creation with both product and event names"""
        base_caption = "An amazing experience"
        product_name = "Luxury Product"
        event_name = "Grand Opening"
        captions = create_social_captions(base_caption, product_name, event_name)
        
        # Check that both specialized caption types are generated
        self.assertIn("Product-Focused", captions)
        self.assertIn("Event-Focused", captions)
        
        # Check total number of caption types
        self.assertEqual(len(captions), 5)  # 3 base + 2 specialized
    
    def test_caption_tone_variety(self):
        """Test that different tones produce different types of captions"""
        base_caption = "A wonderful day"
        captions = create_social_captions(base_caption)
        
        # Check that funny captions contain emojis and casual language
        funny_captions = captions["Funny"]
        self.assertTrue(any("😂" in caption for caption in funny_captions))
        self.assertTrue(any("mood" in caption.lower() for caption in funny_captions))
        
        # Check that professional captions contain business language
        professional_captions = captions["Professional"]
        self.assertTrue(any("excellence" in caption.lower() for caption in professional_captions))
        self.assertTrue(any("quality" in caption.lower() for caption in professional_captions))
        
        # Check that catchy captions contain attention-grabbing elements
        catchy_captions = captions["Catchy"]
        self.assertTrue(any("✨" in caption for caption in catchy_captions))
        self.assertTrue(any("revolutionize" in caption.lower() for caption in catchy_captions))
    
    @patch('app.BlipProcessor.from_pretrained')
    @patch('app.BlipForConditionalGeneration.from_pretrained')
    def test_load_blip_model_success(self, mock_model, mock_processor):
        """Test successful BLIP model loading"""
        # Mock the model and processor
        mock_processor.return_value = Mock()
        mock_model.return_value = Mock()
        
        processor, model = load_blip_model()
        
        # Check that the function returns the mocked objects
        self.assertIsNotNone(processor)
        self.assertIsNotNone(model)
        
        # Check that the pretrained functions were called
        mock_processor.assert_called_once_with("Salesforce/blip-image-captioning-base")
        mock_model.assert_called_once_with("Salesforce/blip-image-captioning-base")
    
    @patch('app.BlipProcessor.from_pretrained')
    def test_load_blip_model_failure(self, mock_processor):
        """Test BLIP model loading failure"""
        # Mock the processor to raise an exception
        mock_processor.side_effect = Exception("Model loading failed")
        
        processor, model = load_blip_model()
        
        # Check that the function returns None for both
        self.assertIsNone(processor)
        self.assertIsNone(model)
    
    def test_caption_length_consistency(self):
        """Test that all caption variations have reasonable length"""
        base_caption = "A simple test"
        captions = create_social_captions(base_caption)
        
        for tone, caption_list in captions.items():
            for caption in caption_list:
                # Check that captions are not too short or too long
                self.assertGreater(len(caption), 20, f"Caption too short: {caption}")
                self.assertLess(len(caption), 200, f"Caption too long: {caption}")
    
    def test_emoji_usage(self):
        """Test that captions use appropriate emojis"""
        base_caption = "A happy moment"
        captions = create_social_captions(base_caption)
        
        # Check that funny captions have emojis
        funny_captions = captions["Funny"]
        emoji_count = sum(1 for caption in funny_captions if any(ord(c) > 127 for c in caption))
        self.assertGreater(emoji_count, 0, "Funny captions should have emojis")
        
        # Check that catchy captions have emojis
        catchy_captions = captions["Catchy"]
        emoji_count = sum(1 for caption in catchy_captions if any(ord(c) > 127 for c in caption))
        self.assertGreater(emoji_count, 0, "Catchy captions should have emojis")

def run_tests():
    """Run all tests"""
    print("🧪 Running Image Caption Generator Tests...")
    print("=" * 50)
    
    # Create test suite
    test_suite = unittest.TestLoader().loadTestsFromTestCase(TestImageCaptionGenerator)
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(test_suite)
    
    # Print summary
    print("\n" + "=" * 50)
    if result.wasSuccessful():
        print("✅ All tests passed!")
    else:
        print(f"❌ {len(result.failures)} tests failed")
        print(f"❌ {len(result.errors)} tests had errors")
    
    return result.wasSuccessful()

if __name__ == "__main__":
    success = run_tests()
    sys.exit(0 if success else 1)
