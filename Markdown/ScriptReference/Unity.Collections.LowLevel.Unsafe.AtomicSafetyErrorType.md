---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyErrorType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyErrorType.html"
source_sha256: 2b1bd3b59dc185e3e76ad49f4d380b5a9964a99b321fe2de2502e42128dee91f
---

# AtomicSafetyErrorType

enumeration

## Declaration

```csharp

```

### Description

Error code for errors related to accessing native container instances in different situations.

Each [NativeContainer](../Manual/JobSystemNativeContainer.md) instance is monitored by an `AtomicSafetyHandle`, which coordinates safe access
to the container. If the container can't be accessed safely, then the `AtomicSafetyHandle` generates an error. The values of this enumeration classify the errors
that are generated in each type of access situation.  
  
You can set custom error messages for each of these error types on a per-type basis. Use `SetCustomErrorMessage` for each value in this enumeration.   
  
Additional resources: [AtomicSafetyHandle.SetCustomErrorMessage](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.SetCustomErrorMessage.md)

### Properties

| Property | Description |
| --- | --- |
| [Deallocated](Unity.Collections.LowLevel.Unsafe.AtomicSafetyErrorType.Deallocated.md) | Error caused by main thread attempting to access the native container after the container memory is deallocated. |
| [DeallocatedFromJob](Unity.Collections.LowLevel.Unsafe.AtomicSafetyErrorType.DeallocatedFromJob.md) | Error caused by worker thread attempting to access the native container after the container memory is deallocated |
| [NotAllocatedFromJob](Unity.Collections.LowLevel.Unsafe.AtomicSafetyErrorType.NotAllocatedFromJob.md) | Error caused by worker thread attempting to access the native container before the container memory is allocated. |
