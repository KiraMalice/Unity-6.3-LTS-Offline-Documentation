---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteBone.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteBone.html"
source_sha256: c488265a3ec71242541af921fa4f0be4c84ee51591c6ee3c17a383bd3763857d
---

# SpriteBone

struct in
UnityEngine.U2D

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Stores a set of information that describes the bind pose of this Sprite.

This struct describes the hierarchy and other spatial relationships between the bones of this Sprite.

### Properties

| Property | Description |
| --- | --- |
| [color](U2D.SpriteBone-color.md) | Shows the color set for the bone in the Editor. |
| [guid](U2D.SpriteBone-guid.md) | The Unique GUID of this bone. |
| [length](U2D.SpriteBone-length.md) | The length of the bone. This is important for the leaf bones to describe their length without needing another bone as the terminal bone. |
| [name](U2D.SpriteBone-name.md) | The name of the bone. This is useful when recreating bone hierarchy at editor or runtime. You can also use this as a way of resolving the bone path when a Sprite is bound to a more complex or richer hierarchy. |
| [parentId](U2D.SpriteBone-parentId.md) | The ID of the parent of this bone. |
| [position](U2D.SpriteBone-position.md) | The position in local space of this bone. |
| [rotation](U2D.SpriteBone-rotation.md) | The rotation of this bone in local space. |
