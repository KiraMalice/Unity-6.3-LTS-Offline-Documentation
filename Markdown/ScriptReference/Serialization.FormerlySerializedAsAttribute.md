---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Serialization.FormerlySerializedAsAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Serialization.FormerlySerializedAsAttribute.html"
source_sha256: 9bb0702ff560f33083c1d8b8be15602cc600a845624d6dbda352fd88a4d74b71
---

# FormerlySerializedAsAttribute

class in
UnityEngine.Serialization

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Use this attribute to rename a field without losing its serialized value.

This is an Editor-only attribute and can't be used at runtime. For example, if you have a class like this:

```csharp
using UnityEngine;

public class MyMonster : MonoBehaviour
{
    public int hitpoints;
}
```

And you would now like to rename this field. You can achieve that by using this attribute:

```csharp
using UnityEngine;
using UnityEngine.Serialization;

public class MyMonster : MonoBehaviour
{
    [FormerlySerializedAs("hitpoints")]
    public int health;
}
```

Unity serializes public variables by default. To serialize private variables, use the SerializeField attribute. For more information, see the [Script Serialization documentation](../Manual/script-serialization.md).

### Properties

| Property | Description |
| --- | --- |
| [oldName](Serialization.FormerlySerializedAsAttribute-oldName.md) | The name of the field before the rename. |

### Constructors

| Constructor | Description |
| --- | --- |
| [FormerlySerializedAsAttribute](Serialization.FormerlySerializedAsAttribute-ctor.md) |  |
