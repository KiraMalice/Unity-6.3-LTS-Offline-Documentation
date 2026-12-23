---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AddComponentMenu.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AddComponentMenu.html"
source_sha256: d2fd63c9fafeef783f7ec02467163704fd23ae4622f91ed0199754db38b0035c
---

# AddComponentMenu

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

The AddComponentMenu attribute allows you to place a script anywhere in the "Component" menu, instead of just the "Component->Scripts" menu.

You can use this to organize the Component menu better and improve the workflow of adding scripts.

```csharp
using UnityEngine;

[AddComponentMenu("Transform/Follow Transform")]
public class FollowTransform : MonoBehaviour
{
}
```

### Properties

| Property | Description |
| --- | --- |
| [componentOrder](AddComponentMenu-componentOrder.md) | The order of the component in the component menu (lower values appear higher in the menu). |

### Constructors

| Constructor | Description |
| --- | --- |
| [AddComponentMenu](AddComponentMenu-ctor.md) | Add an item in the Component menu. |
