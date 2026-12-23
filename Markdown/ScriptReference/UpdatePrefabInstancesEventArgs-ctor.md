---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UpdatePrefabInstancesEventArgs-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UpdatePrefabInstancesEventArgs-ctor.html"
source_sha256: 809f161bcb60932e2e1b8a85fe2c9ea2e86d71399fa058b2dc3e23a6ac20751d
---

# UpdatePrefabInstancesEventArgs Constructor

## Declaration

```csharp
public UpdatePrefabInstancesEventArgs(SceneManagement.Scene scene,
ReadOnly<int> instanceIds);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | The scene containing all of the prefab instances that have been updated. |
| instanceIds | The instance ID for each root [GameObject](GameObject.md) of the prefab instances that have been updated. |

### Description

Constructs a new instance.
