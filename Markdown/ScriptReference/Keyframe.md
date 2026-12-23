---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Keyframe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Keyframe.html"
source_sha256: f21c3ac8e4d725dae981c6948e2275b684667de1eca6b108c74420ca8a95a993
---

# Keyframe

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A keyframe that can be injected into an [AnimationCurve](AnimationCurve.md).

Keyframes are used to control how the value of an [AnimationCurve](AnimationCurve.md) changes over time. Each Keyframe is determined by its position in the [AnimationCurve](AnimationCurve.md) through the [Keyframe.time](Keyframe-time.md) (horizontal axis) and [Keyframe.value](Keyframe-value.md) (vertical axis) properties. You can control how interpolation is handled between different Keyframes and the [AnimationCurve](AnimationCurve.md) slopes through the [Keyframe.inTangent](Keyframe-inTangent.md), [Keyframe.outTangent](Keyframe-outTangent.md), [Keyframe.weightedMode](Keyframe-weightedMode.md), [Keyframe.inWeight](Keyframe-inWeight.md) and [Keyframe.outWeight](Keyframe-outWeight.md) properties. Note that unlike what the [Keyframe.time](Keyframe-time.md) property name might imply, it is not actually tied to time and can simply be thought of as a position on the horizontal axis of a two-dimensional space.  
  
 **Hermite Segment**  
  
 When both keyframes [weightedMode](Keyframe-weightedMode.md) are set to
`WeightedMode.None`, the curve segment is interpolated using a Hermite curve algorithm.
Hermite evaluates faster than Bezier and is the default [weightedMode](Keyframe-weightedMode.md) for a
[Keyframe](Keyframe.md).  
  
 **Bezier Segment**  
  
 Setting [weightedMode](Keyframe-weightedMode.md) will change how the neighbouring segments are
interpolated. Weighted segments are interpolated using a Bezier curve algorithm. For a given weighted
keyframe, the interpolating function uses the [Keyframe.outWeight](Keyframe-outWeight.md) value and the next keyframe’s
[Keyframe.inWeight](Keyframe-inWeight.md) alongside both keyframes [values](Keyframe-value.md) to calculate the curve. If no
weight is set (when either keyframe [Keyframe.weightedMode](Keyframe-weightedMode.md) is set to `WeightedMode.None`),
then a weight value of 1/3 is used.  
  
 Additional resources: [AnimationCurve.AddKey](AnimationCurve.AddKey.md), [AnimationCurve.keys](AnimationCurve-keys.md), [AnimationCurve.Evaluate](AnimationCurve.Evaluate.md).

```csharp
using UnityEngine;

//This script makes the GameObject move back and forth from -5 to +5 on the x-axis
public class KeyFrameExample : MonoBehaviour
{
    AnimationCurve  animCurve = null;

    void Start()
    {
        Keyframe[] ks = new Keyframe[2];

        ks[0] = new Keyframe(0f, -5f); //Create a Keyframe at time 0 with a value of -5f

        ks[1] = new Keyframe(1f, 5f); //Create a Keyframe at time 1 with a value of 5f

        animCurve = new AnimationCurve(ks);
        animCurve.postWrapMode = WrapMode.PingPong; //Set the WrapMode to PingPong in order to make the GameObject go back and forth
    }

    void Update()
    {
        if (animCurve != null)
            transform.position = new Vector3(animCurve.Evaluate(Time.time), 0.0f, 0.0f);
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [inTangent](Keyframe-inTangent.md) | Sets the incoming tangent for this key. The incoming tangent affects the slope of the curve from the previous key to this key. |
| [inWeight](Keyframe-inWeight.md) | Sets the incoming weight for this key. The incoming weight affects the slope of the curve from the previous key to this key. |
| [outTangent](Keyframe-outTangent.md) | Sets the outgoing tangent for this key. The outgoing tangent affects the slope of the curve from this key to the next key. |
| [outWeight](Keyframe-outWeight.md) | Sets the outgoing weight for this key. The outgoing weight affects the slope of the curve from this key to the next key. |
| [time](Keyframe-time.md) | The time of the keyframe. |
| [value](Keyframe-value.md) | The value of the curve at keyframe. |
| [weightedMode](Keyframe-weightedMode.md) | Weighted mode for the keyframe. |

### Constructors

| Constructor | Description |
| --- | --- |
| [Keyframe](Keyframe-ctor.md) | Creates a keyframe with a Keyframe.weightedMode defaulting to WeightedMode.None. |
