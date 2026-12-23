---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CreateAssetObjectEventArgs-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CreateAssetObjectEventArgs-ctor.html"
source_sha256: 50a092cefe7614d24a389973552655a74ccf6a75d74530198d1013ad557ed3a2
---

# CreateAssetObjectEventArgs Constructor

## Declaration

```csharp
public CreateAssetObjectEventArgs(GUID guid,
int instanceId,
SceneManagement.Scene scene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| guid | The [GUID](GUID.md) of the new asset. |
| instanceId | The instance ID of the modified asset. |
| scene | The [Scene](SceneManagement.Scene.md) that contains the new asset. |

### Description

Constructs a new instance.
