---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/NVIDIA.DLSSCommandExecutionData-reset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/NVIDIA.DLSSCommandExecutionData-reset.html"
source_sha256: bdb3891687c12ec74412ef2681a8fa40f1c19d645d8246c3848ea839d78eebd2
---

# [DLSSCommandExecutionData](NVIDIA.DLSSCommandExecutionData.md).reset

## Declaration

```csharp
public int reset;
```

### Description

Indicates whether to invalidate the history buffers.

It is best practice to set this to `true` during camera cuts. For example, when you instantiate, reset, or teleport a camera.
