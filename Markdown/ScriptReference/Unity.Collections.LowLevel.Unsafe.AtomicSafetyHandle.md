---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.html"
source_sha256: ef0bd86492cde8663d5aee8720f2958078da8b38c518e45d4d18eefad71ee47e
---

# AtomicSafetyHandle

struct in
Unity.Collections.LowLevel.Unsafe

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Coordinate safe access to native container memory inside the job system.

`AtomicSafetyHandle` holds a reference to the central information that the safety system stores for a given native container. When a job contains a `NativeContainer` instance, the job
system automatically configures the flags in `AtomicSafetyHandle` to reflect the way that the native container can be used in that job. Each job has a separate `AtomicSafetyHandle` instance for a given native
container.   
  
Use this class when you implement a custom `NativeContainer` type. Every `NativeContainer` instance must contain an `AtomicSafetyHandle` field named `m_Safety`.
For a conceptual overview of AtomicSafetyHandle and the role it plays in the job system, refer to [Implement a custom native container](../Manual/job-system-custom-nativecontainer.md).

### Static Methods

| Method | Description |
| --- | --- |
| [CheckDeallocateAndThrow](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.CheckDeallocateAndThrow.md) | Check if an AtomicSafetyHandle can be deallocated. |
| [CheckExistsAndThrow](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.CheckExistsAndThrow.md) | Check if an AtomicSafetyHandle is valid. |
| [CheckGetSecondaryDataPointerAndThrow](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.CheckGetSecondaryDataPointerAndThrow.md) | Check whether it's safe to create a memory-aliasing view to a native container. |
| [CheckReadAndThrow](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.CheckReadAndThrow.md) | Check whether the referenced native container can be read from. |
| [CheckWriteAndBumpSecondaryVersion](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.CheckWriteAndBumpSecondaryVersion.md) | Check whether the referenced native container can be written to and increment the secondary version number if so. |
| [CheckWriteAndThrow](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.CheckWriteAndThrow.md) | Check whether the referenced native container can be written to. |
| [Create](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.Create.md) | Creates a new AtomicSafetyHandle. |
| [EnforceAllBufferJobsHaveCompleted](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.EnforceAllBufferJobsHaveCompleted.md) | Waits for all jobs running against the AtomicSafetyHandle to complete. |
| [EnforceAllBufferJobsHaveCompletedAndDisableReadWrite](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.EnforceAllBufferJobsHaveCompletedAndDisableReadWrite.md) | Waits for all jobs running against an AtomicSafetyHandle to complete and then disables the read and write access on the AtomicSafetyHandle. |
| [EnforceAllBufferJobsHaveCompletedAndRelease](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.EnforceAllBufferJobsHaveCompletedAndRelease.md) | Waits for all jobs running against an AtomicSafetyHandle to complete and then releases the AtomicSafetyHandle. |
| [GetAllowReadOrWriteAccess](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.GetAllowReadOrWriteAccess.md) | Checks if the AtomicSafetyHandle is configured to allow reading or writing. |
| [GetNestedContainer](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.GetNestedContainer.md) | Checks whether an AtomicSafetyHandle represents a nested container. |
| [GetReaderArray](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.GetReaderArray.md) | Fetches the job handles of all jobs that read from an AtomicSafetyHandle. |
| [GetReaderName](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.GetReaderName.md) | Gets the name of a specified job that reads from an AtomicSafetyHandle. |
| [GetTempMemoryHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.GetTempMemoryHandle.md) | Gets an AtomicSafetyHandle for the temporary memory allocations in a temporary memory scope. |
| [GetTempUnsafePtrSliceHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.GetTempUnsafePtrSliceHandle.md) | Gets a single shared AtomicSafetyHandle. |
| [GetWriter](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.GetWriter.md) | Gets any writers on an AtomicSafetyHandle. |
| [GetWriterName](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.GetWriterName.md) | Gets the debug name of the current writer on an AtomicSafetyHandle. |
| [IsDefaultValue](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.IsDefaultValue.md) | Checks if an AtomicSafetyHandle has its default value. |
| [IsHandleValid](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.IsHandleValid.md) | Checks if an AtomicSafetyHandle is valid. |
| [IsTempMemoryHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.IsTempMemoryHandle.md) | Checks if an AtomicSafetyHandle is the temporary memory safety handle for the active temporary memory scope. |
| [IsValidNonDefaultHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.IsValidNonDefaultHandle.md) | Checks if an AtomicSafetyHandle has been initialized and is valid. |
| [NewStaticSafetyId](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.NewStaticSafetyId.md) | Allocates a new static safety ID to store information for the provided type. |
| [PrepareUndisposable](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.PrepareUndisposable.md) | Marks an AtomicSafetyHandle so that it can't be disposed of. |
| [Release](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.Release.md) | Releases a previously created AtomicSafetyHandle. |
| [SetAllowReadOrWriteAccess](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.SetAllowReadOrWriteAccess.md) | Sets the read or write access on an AtomicSafetyHandle. |
| [SetAllowSecondaryVersionWriting](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.SetAllowSecondaryVersionWriting.md) | Sets whether other AtomicSafetyHandles that use a secondary version number can write to the NativeContainer protected by a given AtomicSafetyHandle. |
| [SetBumpSecondaryVersionOnScheduleWrite](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.SetBumpSecondaryVersionOnScheduleWrite.md) | Sets whether to automatically bump the secondary version when scheduling a job that has write access to the AtomicSafetyHandle. |
| [SetCustomErrorMessage](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.SetCustomErrorMessage.md) | Provides a custom error message for a specific job debugger error type, in cases where additional context can be provided. |
| [SetNestedContainer](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.SetNestedContainer.md) | Sets the nested container flag on an AtomicSafetyHandle. |
| [SetStaticSafetyId](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.SetStaticSafetyId.md) | Assigns a provided static safety ID to an AtomicSafetyHandle. |
| [UseSecondaryVersion](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.UseSecondaryVersion.md) | Switches the AtomicSafetyHandle to the secondary version number. |
| [ValidateNonDefaultHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.ValidateNonDefaultHandle.md) | Checks that the handle has been initialized, and if so, checks that it is still valid. |
