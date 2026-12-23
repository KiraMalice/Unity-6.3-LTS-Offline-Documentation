---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CreateGameObjectHierarchyEventArgs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CreateGameObjectHierarchyEventArgs.html"
source_sha256: aa7d15afec38f106cd30faad184821a55243b36e7ca583f9f1f0050c3cc24f4d
---

# CreateGameObjectHierarchyEventArgs

struct in
UnityEditor

## Declaration

```csharp

```

### Description

A change of this type indicates that a [GameObject](GameObject.md) has been created, possibly with additional objects below it in the hierarchy. This happens for example when [Undo.RegisterCreatedObjectUndo](Undo.RegisterCreatedObjectUndo.md) is used with a [GameObject](GameObject.md).

### Properties

| Property | Description |
| --- | --- |
| [instanceId](CreateGameObjectHierarchyEventArgs-instanceId.md) | The instance ID of the GameObject that has been created. |
| [scene](CreateGameObjectHierarchyEventArgs-scene.md) | The scene containing the GameObject that has been created. |

### Constructors

| Constructor | Description |
| --- | --- |
| [CreateGameObjectHierarchyEventArgs](CreateGameObjectHierarchyEventArgs-ctor.md) | Constructs a new instance. |
