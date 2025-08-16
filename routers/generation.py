from fastapi import APIRouter
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from typing import List

# Import the music generator instance from our ml module
from ml.generator import music_gen

router = APIRouter()


class SoundTrackRequest(BaseModel):
	context: str
	duration: int = Field(..., ge=4, le=60)  # Duration between 4 and 60
	genre: str
	instruments: List[str]
	time_signature: str


@router.post("/generate-soundtrack")
async def generate_soundtrack(request: SoundTrackRequest):
	# Combine all user inputs into a single, rich prompt for the model
	instrument_list = ", ".join(request.instruments)
	full_prompt = (
		f"{request.context}, a {request.genre} track in {request.time_signature} time, "
		f"featuring the following instruments: {instrument_list}."
	)

	# Use the generator to create the audio file
	audio_filepath = music_gen.generate(full_prompt, request.duration)

	return FileResponse(path=audio_filepath, media_type="audio/wav", filename="soundtrack.wav")
