---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.DisposeSentinel.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.DisposeSentinel.Create.html"
source_sha256: 570d900fd563c2fc30ab6f0d1551c3a364d3597e735c269cd6ff648f6f6ab78e
---

# [DisposeSentinel](Unity.Collections.LowLevel.Unsafe.DisposeSentinel.md).Create(AtomicSafetyHandle,DisposeSentinel,int)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| safety | The `AtomicSafetyHandle` to control access to the data related to the newly created `DisposeSentinel`. |
| sentinel | The new `DisposeSentinel`. |
| callSiteStackDepth | The stack depth where to extract the logging information from. |

### Description

Creates a new `AtomicSafetyHandle` and a new `DisposeSentinel`, to be used to track safety and leaks on native data.

When `DisposeSentinel` is created, the call stack is stored in it to log a descriptive error when a memory leak is detected.
