---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.SetBindposes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.SetBindposes.html"
source_sha256: cef8a149a5c36e2ba23a9a8309354bf5e43fb174500dda40bcb87f376545f7f7
---

# [Mesh](Mesh.md).SetBindposes

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void SetBindposes(NativeArray<Matrix4x4> poses);
```

### Parameters

| Parameter | Description |
| --- | --- |
| poses | The array of bind poses to assign to the Mesh. |

### Description

Sets the bind poses of the Mesh.

The bind pose at each index corresponds to the bone with the same index. Additional resources: [SkinnedMeshRenderer.bones](SkinnedMeshRenderer-bones.md).
