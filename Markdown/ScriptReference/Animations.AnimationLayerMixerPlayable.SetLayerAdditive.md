---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationLayerMixerPlayable.SetLayerAdditive.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationLayerMixerPlayable.SetLayerAdditive.html"
source_sha256: 16768a4b96285cb895079d7018d73e43a5860b48b711b1adc4fb908a966390ef
---

# [AnimationLayerMixerPlayable](Animations.AnimationLayerMixerPlayable.md).SetLayerAdditive

## Declaration

```csharp
public void SetLayerAdditive(uint layerIndex,
bool value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| layerIndex | The layer index. |
| value | Whether the layer is additive or not. Set to `true` for an additive blend, or `false` for a regular blend. |

### Description

Specifies whether a layer is additive or not. Additive layers blend with previous layers.

By default, layers are not additive and override the animation from previous layers.
