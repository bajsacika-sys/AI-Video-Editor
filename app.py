import cv2
import numpy as np
from fer import FER
import gradio as gr
import os
from moviepy.editor import VideoFileClip


# --------------------- EMOTION STYLE ---------------------

def apply_emotion_style(frame, target_emotion: str):
    frame = frame.copy()
    overlay = np.zeros_like(frame)

    if target_emotion == "joy":
        overlay[:] = (0, 180, 255)      # warm tone
    elif target_emotion == "sad":
        overlay[:] = (180, 100, 0)      # cold tone
    elif target_emotion == "angry":
        overlay[:] = (0, 0, 180)        # red tone
    elif target_emotion == "surprise":
        frame = cv2.convertScaleAbs(frame, alpha=1.3, beta=10)
        overlay[:] = (255, 255, 255)
    else:
        return frame

    return cv2.addWeighted(frame, 0.8, overlay, 0.2, 0)


# --------------------- CORE PIPELINE ---------------------

def process_video(input_path: str, target_emotion: str, output_path="output.mp4"):
    detector = FER(mtcnn=False)

    cap = cv2.VideoCapture(input_path)
    if not cap.isOpened():
        raise RuntimeError("Could not open video")

    fps = cap.get(cv2.CAP_PROP_FPS) or 25
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        try:
            _ = detector.top_emotion(frame)
        except Exception:
            pass

        styled = apply_emotion_style(frame, target_emotion)
        out.write(styled)

    cap.release()
    out.release()

    try:
        clip_in = VideoFileClip(input_path)
        clip_out = VideoFileClip(output_path)
        final = clip_out.set_audio(clip_in.audio)
        final.write_videofile("output_with_audio.mp4", codec="libx264", audio_codec="aac")
        os.remove(output_path)
        return "output_with_audio.mp4"
    except Exception:
        return output_path


# --------------------- GRADIO UI ---------------------

def gradio_process(video_path, target_emotion):
    if video_path is None:
        raise ValueError("Please upload a video first")
    return process_video(video_path, target_emotion)


with gr.Blocks() as demo:
    gr.Markdown("# 🎬 AI Auto Video Editor — MVP")
    gr.Markdown(
        "Upload a short face video, select an emotional style and get an edited version back."
    )

    with gr.Row():
        input_video = gr.Video(label="Input video (up to 20–30 sec)")
        target = gr.Radio(
            ["joy", "sad", "angry", "surprise"],
            value="joy",
            label="Target emotional style"
        )

    output_video = gr.Video(label="Output video")

    run_btn = gr.Button("Process")
    run_btn.click(gradio_process, inputs=[input_video, target], outputs=output_video)

if __name__ == "__main__":
    demo.launch(share=True)
