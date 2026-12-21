import { StrictMode } from "react";
import { act, cleanup, fireEvent, render, screen } from "@testing-library/react";
import { afterEach, beforeEach, expect, it, vi } from "vitest";
import { submitTest } from "../self-learning-api";
import type { SelfLearningTest } from "../types";
import { TestRunner } from "./TestRunner";

const assessment: SelfLearningTest = {
  id: "practice-1",
  student_id: "student-1",
  subject_id: "subject-1",
  title: "Practice test",
  difficulty: "basic",
  target_topics: [],
  total_questions: 1,
  status: "ready",
  created_at: "2026-10-08T10:00:00Z",
  updated_at: "2026-10-08T10:00:00Z",
  questions: [{
    id: "question-1",
    test_id: "practice-1",
    question_number: 1,
    question_text: "Choose an answer.",
    options: { A: "First answer", B: "Second answer" },
    correct_option: "B",
    explanation: "Practice feedback",
    bloom_level: "remember",
    difficulty: "basic",
    is_quantitative: false,
    step_by_step_solution: [],
    created_at: "2026-10-08T10:00:00Z",
  }],
};

beforeEach(() => {
  vi.useFakeTimers();
});

afterEach(() => {
  cleanup();
  vi.useRealTimers();
  vi.unstubAllGlobals();
});

it("posts the latest answer and full elapsed time once at expiry", async () => {
  const fetchRequest = vi.fn().mockResolvedValue(new Response("{}", {
    headers: { "Content-Type": "application/json" },
  }));
  vi.stubGlobal("fetch", fetchRequest);
  render(
    <StrictMode>
      <TestRunner
        test={assessment}
        onCancel={vi.fn()}
        onSubmit={async (answers, elapsed) => {
          await submitTest(assessment.id, answers, elapsed);
        }}
      />
    </StrictMode>,
  );

  fireEvent.click(screen.getByRole("button", { name: /First answer/ }));
  await act(() => vi.advanceTimersByTimeAsync(59_000));
  fireEvent.click(screen.getByRole("button", { name: /Second answer/ }));
  fireEvent.click(screen.getByRole("button", { name: "Finish Test" }));
  expect(fetchRequest).not.toHaveBeenCalled();

  await act(() => vi.advanceTimersByTimeAsync(1_000));

  expect(fetchRequest).toHaveBeenCalledTimes(1);
  expect(fetchRequest).toHaveBeenCalledWith(
    expect.stringContaining("/api/v1/learning/self-learning/tests/practice-1/submit"),
    expect.objectContaining({
      method: "POST",
      body: JSON.stringify({ answers: { "question-1": "B" }, time_taken_seconds: 60 }),
    }),
  );
  expect(screen.queryByRole("button", { name: "Confirm & Submit" })).not.toBeInTheDocument();
  expect(screen.getByRole("button", { name: /First answer/ })).toBeDisabled();
  await act(() => vi.advanceTimersByTimeAsync(5_000));
  expect(fetchRequest).toHaveBeenCalledTimes(1);
});

it("does not auto-submit again when a manual submission is in progress at expiry", async () => {
  const onSubmit = vi.fn(() => new Promise<void>((resolve) => window.setTimeout(resolve, 2_000)));
  render(<TestRunner test={assessment} onCancel={vi.fn()} onSubmit={onSubmit} />);

  fireEvent.click(screen.getByRole("button", { name: /Second answer/ }));
  await act(() => vi.advanceTimersByTimeAsync(59_000));
  fireEvent.click(screen.getByRole("button", { name: "Finish Test" }));
  fireEvent.click(screen.getByRole("button", { name: "Confirm & Submit" }));
  await act(() => vi.advanceTimersByTimeAsync(1_000));

  expect(onSubmit).toHaveBeenCalledExactlyOnceWith({ "question-1": "B" }, 59);
  await act(() => vi.advanceTimersByTimeAsync(1_000));
  expect(onSubmit).toHaveBeenCalledTimes(1);
});

it("keeps the expired answers available for an explicit retry after a failed request", async () => {
  const onSubmit = vi.fn().mockRejectedValueOnce(new Error("Network unavailable"))
    .mockResolvedValueOnce(undefined);
  render(<TestRunner test={assessment} onCancel={vi.fn()} onSubmit={onSubmit} />);

  fireEvent.click(screen.getByRole("button", { name: /Second answer/ }));
  await act(() => vi.advanceTimersByTimeAsync(65_000));
  expect(onSubmit).toHaveBeenCalledExactlyOnceWith({ "question-1": "B" }, 60);

  fireEvent.click(screen.getByRole("button", { name: "Finish Test" }));
  fireEvent.click(screen.getByRole("button", { name: "Confirm & Submit" }));
  expect(onSubmit).toHaveBeenCalledTimes(2);
  expect(onSubmit).toHaveBeenLastCalledWith({ "question-1": "B" }, 60);
});
