import unittest

from maestro.autonomous.executor import CouncilExecutor, ExecutionRequest, ExecutionResult
from maestro.enums import CouncilId


class FakeIT:
    council = CouncilId.IT
    def execute(self, request):
        return ExecutionResult(request.task_id, request.council, True, {"ok": True})


class ExecutorTests(unittest.TestCase):
    def test_adapter_execution(self):
        ex = CouncilExecutor()
        ex.register(FakeIT())
        result = ex.execute(ExecutionRequest("T1", CouncilId.IT, "CODE", {}))
        self.assertTrue(result.success)
        self.assertTrue(result.output["ok"])


class CouncilResultBoundaryTests(unittest.TestCase):
    """Reject adapter results that do not belong to the requested work.

    These use *test doubles*, not installed councils; a PASS does not attest
    the availability of an IT worker or any of the 18 councils.
    """

    def _execute_with_result(self, result):
        class Adapter:
            council = CouncilId.IT
            def execute(self, request):
                return result
        executor = CouncilExecutor()
        executor.register(Adapter())
        return executor.execute(ExecutionRequest("TASK-17", CouncilId.IT, "CODE", {}))

    def test_correct_identity_and_failure_accepted(self):
        result = self._execute_with_result(
            ExecutionResult("TASK-17", CouncilId.IT, False, error="compile failed")
        )
        self.assertFalse(result.success)

    def test_wrong_task_success_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "identity mismatch"):
            self._execute_with_result(
                ExecutionResult("ANOTHER-TASK", CouncilId.IT, True)
            )

    def test_wrong_council_success_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "identity mismatch"):
            self._execute_with_result(
                ExecutionResult("TASK-17", CouncilId.AY, True)
            )

    def test_plain_string_council_cannot_impersonate_enum(self):
        with self.assertRaisesRegex(ValueError, "identity mismatch"):
            self._execute_with_result(
                ExecutionResult("TASK-17", "IT", True)
            )

    def test_non_boolean_success_is_rejected(self):
        with self.assertRaisesRegex(TypeError, "success must be boolean"):
            self._execute_with_result(
                ExecutionResult("TASK-17", CouncilId.IT, "false")
            )

    def test_untyped_result_is_rejected(self):
        with self.assertRaisesRegex(TypeError, "must return ExecutionResult"):
            self._execute_with_result({"success": True})

    def test_malformed_payload_is_rejected(self):
        with self.assertRaisesRegex(TypeError, "invalid payload types"):
            self._execute_with_result(
                ExecutionResult("TASK-17", CouncilId.IT, True, output="not a dict")
            )

    def test_unregistered_adapter_does_not_execute(self):
        executor = CouncilExecutor()
        with self.assertRaisesRegex(KeyError, "No execution adapter"):
            executor.execute(ExecutionRequest("TASK-17", CouncilId.IT, "CODE", {}))

    def test_duplicate_registration_still_rejected(self):
        executor = CouncilExecutor()
        executor.register(FakeIT())
        with self.assertRaises(ValueError):
            executor.register(FakeIT())


if __name__ == "__main__":
    unittest.main()
