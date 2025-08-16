from fastapi import FastAPI
from pydantic import BaseModel

# Instance of the FastAPI application
app = FastAPI()


# Define the data structure we expect for a request body
# This ensures the input from the frontend is valid
class SoundTrackRequest(BaseModel):
	prompt: str
	duration: int = 8  # Default duration of 8 seconds


@app.get("/")
def read_root():
	"""
    Root endpoint to check if the API is running.
    """
	return {"message": "AI Soundtrack Generator API is online!"}


@app.post("/generate-soundtrack")
def generate_soundtrack(request: SoundTrackRequest):
	"""
    This is the main endpoint. For now, it just confirms
    it received the prompt. Later, we will add the AI model logic here.
    """
	print(f"Received prompt: {request.prompt}")
	print(f"Requested duration: {request.duration} seconds")

	# TODO: Add AI model logic here

	return {
		"status": "success",
		"received_prompt": request.prompt,
		"info": "This is a placeholder response. No audio generated yet."
	}
