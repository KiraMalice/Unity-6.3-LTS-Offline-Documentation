---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectReferenceKeyframe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectReferenceKeyframe.html"
source_sha256: 7d8fe1a88550e9aa17cb4994b1ff767eacfd93166874781b0e5b97fb362f003f
---

# ObjectReferenceKeyframe

struct in
UnityEditor

## Declaration

```csharp

```

### Description

Keyframe to an Object reference.

Use an object reference keyframe to create an array of Object references. An [AnimationClip](AnimationClip.md) uses an array of Object references to animate properties.  
  
Use the [AnimationUtility.SetObjectReferenceCurve](AnimationUtility.SetObjectReferenceCurve.md) and [AnimationUtility.SetObjectReferenceCurves](AnimationUtility.SetObjectReferenceCurves.md) methods to assign [ObjectReferenceKeyframe](ObjectReferenceKeyframe.md) arrays of Object reference properties to an [AnimationClip](AnimationClip.md). Use the [AnimationUtility.GetObjectReferenceCurve](AnimationUtility.GetObjectReferenceCurve.md) method to retrieve an [ObjectReferenceKeyframe](ObjectReferenceKeyframe.md) array for an Object reference property.  
  
Additional resources: [AnimationClip](AnimationClip.md) [AnimationUtility.SetObjectReferenceCurve](AnimationUtility.SetObjectReferenceCurve.md) [AnimationUtility.SetObjectReferenceCurves](AnimationUtility.SetObjectReferenceCurves.md)
[AnimationUtility.GetObjectReferenceCurve](AnimationUtility.GetObjectReferenceCurve.md).

```csharp
using UnityEditor;
using UnityEngine;

static class AnimationClipWithObjectReferenceKeyframesExample
{
    // This example creates an AnimationClip of a sequence of sprites selected
    // in the project view. The clip is saved as an asset in the project.
    [MenuItem("Example/Create Flip Book Animation Clip From Sprites")]
    static void CreateFlipBookAnimationClipFromSprites()
    {
        var selectedSprites = Selection.GetFiltered<Sprite>(SelectionMode.Unfiltered);
        if (selectedSprites == null || selectedSprites.Length == 0)
        {
            Debug.LogError("Please select sprites in the project view to create a clip for.");
            return;
        }

        AnimationClip clip = new AnimationClip();

        var spriteCurve = new ObjectReferenceKeyframe[selectedSprites.Length];
        for (int i = 0; i < selectedSprites.Length; ++i)
        {
            var sprite = selectedSprites[i];
            spriteCurve[i] = new ObjectReferenceKeyframe
            {
                time = i/clip.frameRate,
                value = sprite
            };
        }

        var spriteBinding = EditorCurveBinding.PPtrCurve("", typeof(SpriteRenderer), "m_Sprite");
        AnimationUtility.SetObjectReferenceCurve(clip, spriteBinding, spriteCurve);

        AssetDatabase.CreateAsset(clip, AssetDatabase.GenerateUniqueAssetPath($"Assets/FlipBookClip.anim"));
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [time](ObjectReferenceKeyframe-time.md) | The time of the keyframe. |
| [value](ObjectReferenceKeyframe-value.md) | The Object reference value of the keyframe. |
