---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.SetCustomErrorMessage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.SetCustomErrorMessage.html"
source_sha256: a3105874ae491562481520d87829be14f791dc600b0bbf34a608ef36b7cb9ab6
---

# [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md).SetCustomErrorMessage

## Declaration

```csharp
public static void SetCustomErrorMessage(int staticSafetyId,
Unity.Collections.LowLevel.Unsafe.AtomicSafetyErrorType errorType,
byte* messageBytes,
int byteCount);
```

### Parameters

| Parameter | Description |
| --- | --- |
| staticSafetyId | The static safety ID with which the provided custom error message should be associated. This ID must have been allocated with [NewStaticSafetyId](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.NewStaticSafetyId.md). Passing 0 is invalid because 0 is the default static safety ID, and its error messages cann't be modified. |
| errorType | The class of error that should use the provided custom error message instead of the default job debugger error message. |
| messageBytes | The error message to use for the specified error type. This should be a UTF8-encoded byte array, and doesn't have to be null-terminated. |
| byteCount | The number of bytes in the `messageBytes` array, excluding the optional null terminator. |

### Description

Provides a custom error message for a specific job debugger error type, in cases where additional context can be provided.

The job debugger uses the specified static safety ID and error type to look up error messages for [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md) instances. You
should provide a message for each applicable type of error defined in [AtomicSafetyErrorType](Unity.Collections.LowLevel.Unsafe.AtomicSafetyErrorType.md). Without a specific error message, the job debugger only gives general
error messages that might not clearly identify the source of the error.  
  
If the message contains any of the following sequences, they are replaced with the corresponding context-specific data (if available) when the message is emitted:

- {2} = this job name. example: "BoidsJob"
- {3} = this job field. example: "BoidsJob.boidsBuffer"
- {5} = this owner type. example: "NativeArray<int>"
