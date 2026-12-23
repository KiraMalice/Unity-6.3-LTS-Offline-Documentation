---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.FrameDataView.ResolveMethodInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.FrameDataView.ResolveMethodInfo.html"
source_sha256: f530bdfb3660a1b5350db47c0cf32ac83bf58e0c9daca1fa54d448b94ffb377b
---

# [FrameDataView](Profiling.FrameDataView.md).ResolveMethodInfo

## Declaration

```csharp
public Profiling.FrameDataView.MethodInfo ResolveMethodInfo(ulong addr);
```

### Parameters

| Parameter | Description |
| --- | --- |
| addr | Instruction pointer. |

### Returns

**MethodInfo**
Method name and location information.

### Description

Returns method name and location information for the specified method address.

Use *ResolveMethodInfo* to retrieve fully qualified method name of an instruction pointer in the callstack obtained with [GetItemCallstack](Profiling.FrameDataView.GetItemCallstack.md).
