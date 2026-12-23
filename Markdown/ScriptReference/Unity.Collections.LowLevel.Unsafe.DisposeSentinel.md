---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.DisposeSentinel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.DisposeSentinel.html"
source_sha256: 6e34d55306631dd373a4bd39e1f99f45a4ed74c0618fc96290e7eb4272f58232
---

# DisposeSentinel

class in
Unity.Collections.LowLevel.Unsafe

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Contains methods that automatically detect memory leaks.

The methods in `DisposeSentinel` are used by NativeContainer instances to automatically track memory leaks, and report them to you. However, you should use the UnsafeUtililty.MallocTracked
method over `DisposeSentinel` where possible.  
  
`DisposeSentinel` is a managed object that's only referenced by the `NativeContainer` that holds the native data that you don't want to leak. The `DisposeSentinel`
finalizer is invoked when there aren't any references to the NativeContainer that owns it, and checks if the referenced data has been disposed correctly. If the data
hasn't been disposed of correctly, `DisposeSentinel` logs an error containing the information about when the initial allocation happened.  
  
`DisposeSentinel` creates garbage for the garbage collector to pick up, and any memory leaks are reported upon domain shutdown or reload.  
  
You can only use the `DisposeSentinel` class when ENABLE\_UNITY\_COLLECTIONS\_CHECKS is defined.  
  
Additional resources: the example in [NativeContainerAttribute](Unity.Collections.LowLevel.Unsafe.NativeContainerAttribute.md).

### Static Methods

| Method | Description |
| --- | --- |
| [Clear](Unity.Collections.LowLevel.Unsafe.DisposeSentinel.Clear.md) | Clears the DisposeSentinel. |
| [Create](Unity.Collections.LowLevel.Unsafe.DisposeSentinel.Create.md) | Creates a new AtomicSafetyHandle and a new DisposeSentinel, to be used to track safety and leaks on native data. |
| [Dispose](Unity.Collections.LowLevel.Unsafe.DisposeSentinel.Dispose.md) | Releases the AtomicSafetyHandle and clears the DisposeSentinel. |
