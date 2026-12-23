---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DestroyGameObjectHierarchyEventArgs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DestroyGameObjectHierarchyEventArgs.html"
source_sha256: fa2905f285c2585b7489fee6d95222af792e86f684f7050f86cff9969463b2fd
---

# DestroyGameObjectHierarchyEventArgs

struct in
UnityEditor

## Declaration

```csharp

```

### Description

A change of this type indicates that a [GameObject](GameObject.md) and the entire hierarchy below it has been destroyed. This happens for example when [Undo.DestroyObjectImmediate](Undo.DestroyObjectImmediate.md) is used with an [GameObject](GameObject.md).

### Properties

| Property | Description |
| --- | --- |
| [instanceId](DestroyGameObjectHierarchyEventArgs-instanceId.md) | The instance ID of the GameObject that has been destroyed. |
| [parentInstanceId](DestroyGameObjectHierarchyEventArgs-parentInstanceId.md) | The instance ID for the parent GameObject of the GameObject that has been destroyed. |
| [scene](DestroyGameObjectHierarchyEventArgs-scene.md) | The scene containing the GameObject that has been destroyed. |

### Constructors

| Constructor | Description |
| --- | --- |
| [DestroyGameObjectHierarchyEventArgs](DestroyGameObjectHierarchyEventArgs-ctor.md) | Constructs a new instance. |
