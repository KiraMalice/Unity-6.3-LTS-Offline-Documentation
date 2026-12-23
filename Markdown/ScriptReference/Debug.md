---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Debug.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Debug.html"
source_sha256: df1fc3bfaab2cddc8c31b1e3d4799aef962412e3b9c543b63755f92b3e44751b
---

# Debug

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

[Switch to Manual](../Manual/class-Debug.md "Go to Debug Component in the Manual")

## Declaration

```csharp

```

### Description

Class containing methods to ease debugging while developing a game.

### Static Properties

| Property | Description |
| --- | --- |
| [developerConsoleEnabled](Debug-developerConsoleEnabled.md) | Allows you to enable or disable the developer console. |
| [developerConsoleVisible](Debug-developerConsoleVisible.md) | Controls whether the development console is visible. |
| [isDebugBuild](Debug-isDebugBuild.md) | In the Build Settings dialog there is a check box called "Development Build". |
| [unityLogger](Debug-unityLogger.md) | Get default debug logger. |

### Static Methods

| Method | Description |
| --- | --- |
| [Assert](Debug.Assert.md) | Assert a condition and logs an error message to the Unity console on failure. |
| [AssertFormat](Debug.AssertFormat.md) | Assert a condition and logs a formatted error message to the Unity console on failure. |
| [Break](Debug.Break.md) | Pauses the editor. |
| [CheckIntegrity](Debug.CheckIntegrity.md) | Performs an integrity check of the currently running process and return discovered errors. |
| [ClearDeveloperConsole](Debug.ClearDeveloperConsole.md) | Clears all previously printed messages, warnings, and errors from the developer console. |
| [DrawLine](Debug.DrawLine.md) | Draws a line between specified start and end points. |
| [DrawRay](Debug.DrawRay.md) | Draws a line from start to start + dir in world coordinates. |
| [ExtractStackTraceNoAlloc](Debug.ExtractStackTraceNoAlloc.md) | Populate an unmanaged buffer with the current managed call stack as a sequence of UTF-8 bytes, without allocating GC memory. Returns the number of bytes written into the buffer. |
| [IsValidationLevelEnabled](Debug.IsValidationLevelEnabled.md) | Returns whether a given validation level is currently enabled. |
| [Log](Debug.Log.md) | Logs a message to the Unity Console. |
| [LogAssertion](Debug.LogAssertion.md) | A variant of Debug.Log that logs an assertion message to the console. |
| [LogAssertionFormat](Debug.LogAssertionFormat.md) | Logs a formatted assertion message to the Unity console. |
| [LogError](Debug.LogError.md) | A variant of Debug.Log that logs an error message to the console. |
| [LogErrorFormat](Debug.LogErrorFormat.md) | Logs a formatted error message to the Unity console. |
| [LogException](Debug.LogException.md) | A variant of Debug.Log that logs an error message from an exception to the console. |
| [LogFormat](Debug.LogFormat.md) | Logs a formatted message to the Unity Console. |
| [LogWarning](Debug.LogWarning.md) | A variant of Debug.Log that logs a warning message to the console. |
| [LogWarningFormat](Debug.LogWarningFormat.md) | Logs a formatted warning message to the Unity Console. |
| [RetrieveStartupLogs](Debug.RetrieveStartupLogs.md) | Returns any captured startup logs |
