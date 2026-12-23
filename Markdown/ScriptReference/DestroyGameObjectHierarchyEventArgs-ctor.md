---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DestroyGameObjectHierarchyEventArgs-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DestroyGameObjectHierarchyEventArgs-ctor.html"
source_sha256: 30f4a3955f633dcaea662fc8a23daff0b821fe5cf3a782ff2c3499e2862114b8
---

# DestroyGameObjectHierarchyEventArgs Constructor

## Declaration

```csharp
public DestroyGameObjectHierarchyEventArgs(int instanceId,
SceneManagement.Scene scene);
```

## Declaration

```csharp
public DestroyGameObjectHierarchyEventArgs(int instanceId,
int parentInstanceId,
SceneManagement.Scene scene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| instanceId | The instance ID of the [GameObject](GameObject.md) that has been destroyed. |
| parentInstanceId | The instance ID for the parent [GameObject](GameObject.md) of the [GameObject](GameObject.md) that has been destroyed. |
| scene | The [Scene](SceneManagement.Scene.md) containing the [GameObject](GameObject.md) that has been destroyed. |

### Description

Constructs a new instance.
