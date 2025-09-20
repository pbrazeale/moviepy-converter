import cv2
import imageio

def main():
    # Skip every N frames (e.g., 5 = keep every 5th frame)
    frame_skip_interval = 15
    
    # Resize target for output GIF
    output_width = 360
    output_height = 640

    cap = cv2.VideoCapture(r'Time Traker.mp4')
    
    if not cap.isOpened():
        print("Error: Could not open video file.")
        return

    output_path = r'Time Traker.gif'

    frame_index = 0
    saved_frame_count = 0

    with imageio.get_writer(output_path, mode='I', fps=3) as writer:
        while True:
            ret, frame = cap.read()
            if not ret:
                print(f"End of video or failed to read frame at index {frame_index}")
                break

            # Only write every Nth frame
            if frame_index % frame_skip_interval == 0:
                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                frame_resized = cv2.resize(frame_rgb, (output_width, output_height))
                writer.append_data(frame_resized)
                saved_frame_count += 1
                print(f"Saved frame {frame_index}")

            frame_index += 1

            # Optional: live preview
            cv2.imshow('Preview', frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                print("User quit early.")
                break

    cap.release()
    cv2.destroyAllWindows()

    if saved_frame_count < 2:
        print("⚠️ Not enough frames saved for a valid GIF.")
    else:
        print(f"✅ GIF saved successfully with {saved_frame_count} frames to: {output_path}")

if __name__ == "__main__":
    main()
