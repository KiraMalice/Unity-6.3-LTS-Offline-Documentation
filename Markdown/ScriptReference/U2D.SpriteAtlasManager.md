---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteAtlasManager.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteAtlasManager.html"
source_sha256: 5f1326ab58de882d9b7db085de3233c8838f06cd53e634081dd17e1badf114ee
---

# SpriteAtlasManager

class in
UnityEngine.U2D

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Manages [SpriteAtlas](U2D.SpriteAtlas.md) during runtime.

A [Sprite](Sprite.md) can be loaded without referencing any Sprite Atlas, thus having no texture. It will be invisible until the user registers an atlas to the Sprite by listening to the [SpriteAtlasManager.atlasRequested](U2D.SpriteAtlasManager-atlasRequested.md) callback. When triggered, it will pass in the atlas tag and a System.Action which will take in an atlas object.

### Events

| Event | Description |
| --- | --- |
| [atlasRegistered](U2D.SpriteAtlasManager-atlasRegistered.md) | Trigger when a SpriteAtlas is registered via invoking the callback in SpriteAtlasManager.atlasRequested. |
| [atlasRequested](U2D.SpriteAtlasManager-atlasRequested.md) | Trigger when any Sprite was bound to SpriteAtlas but couldn't locate the atlas asset during runtime. |
