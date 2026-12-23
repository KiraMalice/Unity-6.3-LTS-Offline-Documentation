---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Playables.MaterialEffectPlayable.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Playables.MaterialEffectPlayable.Create.html"
source_sha256: 2f61d431ce5384cfc21ea53f3744174886fbb4e1d04d1c6797f5938c1f843304
---

**Experimental**: this API is experimental and might be changed or removed in the future.

#

### Parameters

| Parameter | Description |
| --- | --- |
| graph | The [PlayableGraph](Playables.PlayableGraph.md) object that will own the [MaterialEffectPlayable](Experimental.Playables.MaterialEffectPlayable.md). |
| material | [Material](Material.md) used to modify linked texture playable inputs. |
| pass | Shader pass index.(Note: -1 for all passes). |

### Returns

**MaterialEffectPlayable**
A [MaterialEffectPlayable](Experimental.Playables.MaterialEffectPlayable.md) linked to the [PlayableGraph](Playables.PlayableGraph.md).

### Description

Creates a [MaterialEffectPlayable](Experimental.Playables.MaterialEffectPlayable.md) in the [PlayableGraph](Playables.PlayableGraph.md).

NOTE: Each MaterialEffectPlayable input is connected to the selected Material’s texture properties (ie. texture input 0 is connected to the Material’s first texture property, texture input 1 to the second texture property, etc.)
