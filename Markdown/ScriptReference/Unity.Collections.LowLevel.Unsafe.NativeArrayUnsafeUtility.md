---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeArrayUnsafeUtility.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeArrayUnsafeUtility.html"
source_sha256: 25aa92cfb7c689a4ce7017672695bfb82cb6597895d91d4281e76e4a1bb67d9f
---

# NativeArrayUnsafeUtility

class in
Unity.Collections.LowLevel.Unsafe

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Contains [unsafe](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/unsafe) methods for
working with  [NativeArray](Unity.Collections.NativeArray_1.md) instances.

This class contains methods that you can use to perform unsafe operations that ignore the job safety system. For example, if you are
implementing your own [custom native container](../Manual/job-system-custom-nativecontainer.md), you might want to call `NativeArray` methods that cause the safety
system to produce errors, even though you're implementing these methods safely. `NativeArrayUnsafeUtility` allows you to perform these operations without
triggering errors in the safety system.

### Static Methods

| Method | Description |
| --- | --- |
| [ConvertExistingDataToNativeArray](Unity.Collections.LowLevel.Unsafe.NativeArrayUnsafeUtility.ConvertExistingDataToNativeArray.md) | Converts a buffer to a NativeArray. |
| [GetAtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.NativeArrayUnsafeUtility.GetAtomicSafetyHandle.md) | Gets the AtomicSafetyHandle that is used for safety control on a NativeArray. |
| [GetUnsafeBufferPointerWithoutChecks](Unity.Collections.LowLevel.Unsafe.NativeArrayUnsafeUtility.GetUnsafeBufferPointerWithoutChecks.md) | Gets the pointer to the data owner of a NativeArray, without performing checks. |
| [GetUnsafePtr](Unity.Collections.LowLevel.Unsafe.NativeArrayUnsafeUtility.GetUnsafePtr.md) | Gets the pointer to the memory buffer owner of a NativeArray, and checks whether there is write access to the NativeArray. If there is no write access to the NativeArray, an InvalidOperationException is thrown. |
| [GetUnsafeReadOnlyPtr](Unity.Collections.LowLevel.Unsafe.NativeArrayUnsafeUtility.GetUnsafeReadOnlyPtr.md) | Gets a pointer to the memory buffer of a NativeArray or NativeArray.ReadOnly. |
| [SetAtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.NativeArrayUnsafeUtility.SetAtomicSafetyHandle.md) | Sets a new AtomicSafetyHandle on a NativeArray. |
