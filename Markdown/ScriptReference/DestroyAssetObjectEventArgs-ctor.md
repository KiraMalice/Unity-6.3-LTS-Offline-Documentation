---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DestroyAssetObjectEventArgs-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DestroyAssetObjectEventArgs-ctor.html"
source_sha256: bd2990904675d5434240cf6cc2b6847341a8d60b49c77c7bfccb4da436ccb5d6
---

# DestroyAssetObjectEventArgs Constructor

## Declaration

```csharp
public DestroyAssetObjectEventArgs(GUID guid,
int instanceId,
SceneManagement.Scene scene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| guid | The [GUID](GUID.md) of the removed asset. |
| instanceId | The instance ID of the modified asset. |
| scene | The [Scene](SceneManagement.Scene.md) that contained the asset. |

### Description

Constructs a new instance.
