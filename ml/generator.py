import torch
from transformers import AutoProcessor, MusicgenForConditionalGeneration
import scipy


class MusicGenerator:
	def __init__(self):
		# Set up the device
		self.device = torch.device("mps") if torch.backends.mps.is_available() else torch.device("cpu")
		print(f"MusicGenerator using device: {self.device}")

		# Load the processor and model
		self.processor = AutoProcessor.from_pretrained("facebook/musicgen-small")
		self.model = MusicgenForConditionalGeneration.from_pretrained("facebook/musicgen-small").to(self.device)
		self.sampling_rate = self.model.config.audio_encoder.sampling_rate

	def generate(self, prompt: str, duration: int):
		print(f"Generating with prompt: '{prompt}' for {duration} seconds.")

		# Prepare inputs for the model
		inputs = self.processor(
			text=[prompt],
			padding=True,
			return_tensors="pt"
		).to(self.device)

		# Calculate max tokens based on duration
		max_new_tokens = int(duration * 256 / 5)  # Heuristic for this model

		# Generate audio
		audio_values = self.model.generate(**inputs, max_new_tokens=max_new_tokens)

		# Move tensor to CPU and convert to numpy
		audio_numpy = audio_values.cpu().numpy().squeeze()

		# Save to file and return path
		output_filename = "output.wav"
		scipy.io.wavfile.write(output_filename, rate=self.sampling_rate, data=audio_numpy)
		return output_filename


# Create a single instance of the generator to be used by the API
music_gen = MusicGenerator()
