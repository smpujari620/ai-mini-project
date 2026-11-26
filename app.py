def summarize_note(note_text):
  sentences = [s.strip() for s in note_text.split(".") if s.strip()]
  key_points = sentences[:2]
  return "\n".join(f"- {point}" for point in key_points)


def main():
  print("=== AI Study Helper Mini Project ===")
  topic = input("Enter study topic: ").strip() or "General Topic"
  notes = input("Paste a short study note (2-3 sentences): ").strip()

  if not notes:
    notes = (
        "Machine learning splits data into training and testing sets. Models"
        " are evaluated on unseen data to check accuracy."
    )

  print(f"\nKey Takeaways for {topic}:")
  print(summarize_note(notes))


if __name__ == "__main__":
  main()