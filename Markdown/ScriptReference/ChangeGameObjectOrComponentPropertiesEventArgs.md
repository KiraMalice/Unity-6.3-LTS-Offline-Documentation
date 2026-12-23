---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ChangeGameObjectOrComponentPropertiesEventArgs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ChangeGameObjectOrComponentPropertiesEventArgs.html"
source_sha256: c2769bf008b48951873469ad9b43103a2f9f07508bd13b30e98851469677ba91
---

# ChangeGameObjectOrComponentPropertiesEventArgs

struct in
UnityEditor

## Declaration

```csharp

```

### Description

A change of this type indicates that a property of a [GameObject](GameObject.md) or [Component](Component.md) has changed. This happens for example when [Undo.RecordObject](Undo.RecordObject.md) is used with an instance of a [Component](Component.md).

### Properties

| Property | Description |
| --- | --- |
| [instanceId](ChangeGameObjectOrComponentPropertiesEventArgs-instanceId.md) | The instance ID of the modified GameObject or Component. |
| [scene](ChangeGameObjectOrComponentPropertiesEventArgs-scene.md) | The Scene that contains the GameObject associated with the change. If a Component is changed, this is the GameObject to which the component belongs. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ChangeGameObjectOrComponentPropertiesEventArgs](ChangeGameObjectOrComponentPropertiesEventArgs-ctor.md) | Constructs a new instance. |
