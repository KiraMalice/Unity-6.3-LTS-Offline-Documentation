---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationUtility.GetObjectReferenceCurveBindings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationUtility.GetObjectReferenceCurveBindings.html"
source_sha256: d0031455fc05f7c777cfb9c2cc237672669d4c0bb558bf92917c92234017a560
---

# [AnimationUtility](AnimationUtility.md).GetObjectReferenceCurveBindings

## Declaration

```csharp
public static EditorCurveBinding[] GetObjectReferenceCurveBindings(AnimationClip clip);
```

### Description

Retrieves the object reference curve bindings stored in the animation clip.

Use this method to find which object reference properties are animatable.  
  
Unity has two types of animation: float curve and object reference curve. A float curve is a classic curve that animates a float property over time. An object reference curve is a construct that animates an object reference property over time.  
  
This method only retrieves the object reference curve bindings. See [AnimationUtility.GetCurveBindings](AnimationUtility.GetCurveBindings.md) for float curves.

```csharp
using UnityEditor;
using UnityEngine;

// Editor window for listing all object reference curves in an animation clip
public class ClipInfo : EditorWindow
{
    private AnimationClip clip;

    [MenuItem("Window/Clip Info")]
    static void Init()
    {
        GetWindow(typeof(ClipInfo));
    }

    public void OnGUI()
    {
        clip = EditorGUILayout.ObjectField("Clip", clip, typeof(AnimationClip), false) as AnimationClip;

        EditorGUILayout.LabelField("Object reference curves:");
        if (clip != null)
        {
            foreach (var binding in AnimationUtility.GetObjectReferenceCurveBindings(clip))
            {
                ObjectReferenceKeyframe[] keyframes = AnimationUtility.GetObjectReferenceCurve(clip, binding);
                EditorGUILayout.LabelField(binding.path + "/" + binding.propertyName + ", Keys: " + keyframes.Length);
            }
        }
    }
}
```
