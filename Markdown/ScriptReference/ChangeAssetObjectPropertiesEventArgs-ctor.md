---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ChangeAssetObjectPropertiesEventArgs-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ChangeAssetObjectPropertiesEventArgs-ctor.html"
source_sha256: 61ccc9221ba1c91bd5f778abb720d3d600f35a0e1cedb683d9ac3b7f746679c9
---

# ChangeAssetObjectPropertiesEventArgs Constructor

## Declaration

```csharp
public ChangeAssetObjectPropertiesEventArgs(GUID guid,
int instanceId,
SceneManagement.Scene scene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| guid | The [GUID](GUID.md) of the changed asset. |
| instanceId | The instance ID of the modified asset. |
| scene | The [Scene](SceneManagement.Scene.md) that contains the modified asset. |

### Description

Constructs a new instance.
