---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationUtility.GetCurveBindings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationUtility.GetCurveBindings.html"
source_sha256: 2c5df636b4c7c3f23bc82510b00c27ec288ae9276f463fb67d0f3ffc22387b6b
---

# [AnimationUtility](AnimationUtility.md).GetCurveBindings

## Declaration

```csharp
public static EditorCurveBinding[] GetCurveBindings(AnimationClip clip);
```

### Description

Retrieves the float curve bindings in an animation clip.

Unity has two types of animation: float curve and object reference curve. A float curve is a classic curve that animates a float property over time. An object reference curve is a construct that animates an object reference property over time.  
  
This method returns the float curve bindings. See [AnimationUtility.GetObjectReferenceCurveBindings](AnimationUtility.GetObjectReferenceCurveBindings.md) for object reference curves.

```csharp
using UnityEditor;
using UnityEngine;

// Editor window for listing all float curves in an animation clip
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

        EditorGUILayout.LabelField("Curves:");
        if (clip != null)
        {
            foreach (var binding in AnimationUtility.GetCurveBindings(clip))
            {
                AnimationCurve curve = AnimationUtility.GetEditorCurve(clip, binding);
                EditorGUILayout.LabelField(binding.path + "/" + binding.propertyName + ", Keys: " + curve.keys.Length);
            }
        }
    }
}
```
