---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationMode.html"
source_sha256: 887df3c639962cadf85c40746172539c0fa68346e2162bf8ce0070760bf182e6
---

# AnimationMode

class in
UnityEditor

## Declaration

```csharp

```

### Description

[AnimationMode](AnimationMode.md) is used by the [AnimationWindow](AnimationWindow.md) to store properties modified
by the [AnimationClip](AnimationClip.md) playback.

When exiting [AnimationMode](AnimationMode.md) all properties are reverted to their
default state. Animated properties are also highlighted by the inspector. Use
[StartAnimationMode](AnimationMode.StartAnimationMode.md) to enter Animation mode. In Animation mode the
editor is tinted to show that it is animating. Properties can be animated via
[SampleAnimationClip](AnimationMode.SampleAnimationClip.md).  
  
The following script example shows how a GameObject can be animated. [AnimationMode](AnimationMode.md) has
functions which support this. The demo can be launched from the "Examples/AnimationMode demo"
menu. Once this demo starts it requires a GameObject to be selected in the Scene window.
(This example requires the game to not be running in the Game view.) After a
GameObject has been selected the example window will change. Choose a created animation clip
for the chosen GameObject. Once the animation clip has been loaded the
animation can be applied to the GameObject. Clicking the Animate button adds a slider to the
window. Using the slider will apply the animation to the selected GameObject. The Lock
button prevents the animation to be applied to a different GameObject.

```csharp
using UnityEngine;
using UnityEditor;

public class ExampleClass : EditorWindow
{
    protected GameObject go;
    protected AnimationClip animationClip;
    protected float time = 0.0f;
    protected bool lockSelection = false;
    protected bool animationMode = false;

    [MenuItem("Examples/AnimationMode demo", false, 2000)]
    public static void DoWindow()
    {
        var window = GetWindowWithRect<ExampleClass>(new Rect(0, 0, 300, 80));
        window.Show();
    }

    // Has a GameObject been selection?
    public void OnSelectionChange()
    {
        if (!lockSelection)
        {
            go = Selection.activeGameObject;
            Repaint();
        }
    }

    // Main editor window
    public void OnGUI()
    {
        // Wait for user to select a GameObject
        if (go == null)
        {
            EditorGUILayout.HelpBox("Please select a GameObject", MessageType.Info);
            return;
        }

        // Animate and Lock buttons.  Check if Animate has changed
        GUILayout.BeginHorizontal();
        EditorGUI.BeginChangeCheck();
        GUILayout.Toggle(AnimationMode.InAnimationMode(), "Animate");
        if (EditorGUI.EndChangeCheck())
            ToggleAnimationMode();

        GUILayout.FlexibleSpace();
        lockSelection = GUILayout.Toggle(lockSelection, "Lock");
        GUILayout.EndHorizontal();

        // Slider to use when Animate has been ticked
        EditorGUILayout.BeginVertical();
        animationClip = EditorGUILayout.ObjectField(animationClip, typeof(AnimationClip), false) as AnimationClip;
        if (animationClip != null)
        {
            float startTime = 0.0f;
            float stopTime  = animationClip.length;
            time = EditorGUILayout.Slider(time, startTime, stopTime);
        }
        else if (AnimationMode.InAnimationMode())
            AnimationMode.StopAnimationMode();
        EditorGUILayout.EndVertical();
    }

    void Update()
    {
        if (go == null)
            return;

        if (animationClip == null)
            return;

        // Animate the GameObject
        if (!EditorApplication.isPlaying && AnimationMode.InAnimationMode())
        {
            AnimationMode.BeginSampling();
            AnimationMode.SampleAnimationClip(go, animationClip, time);
            AnimationMode.EndSampling();

            SceneView.RepaintAll();
        }
    }

    void ToggleAnimationMode()
    {
        if (AnimationMode.InAnimationMode())
            AnimationMode.StopAnimationMode();
        else
            AnimationMode.StartAnimationMode();
    }
}
```

### Static Properties

| Property | Description |
| --- | --- |
| [animatedPropertyColor](AnimationMode-animatedPropertyColor.md) | The color used to show that a property is currently being animated. |
| [candidatePropertyColor](AnimationMode-candidatePropertyColor.md) | The color used to show that an animated property has been modified. |
| [recordedPropertyColor](AnimationMode-recordedPropertyColor.md) | The color used to show that an animated property automatically records changes in the animation clip. |

### Static Methods

| Method | Description |
| --- | --- |
| [AddEditorCurveBinding](AnimationMode.AddEditorCurveBinding.md) | Marks a property defined by an EditorCurveBinding as currently being animated. |
| [AddPropertyModification](AnimationMode.AddPropertyModification.md) | Marks a property as currently being animated. |
| [BeginSampling](AnimationMode.BeginSampling.md) | Initialise the start of the animation clip sampling. |
| [EndSampling](AnimationMode.EndSampling.md) | Finish the sampling of the animation clip. |
| [InAnimationMode](AnimationMode.InAnimationMode.md) | Checks whether the Editor is in Animation mode. |
| [IsPropertyAnimated](AnimationMode.IsPropertyAnimated.md) | Checks whether the specified property is in Animation mode and is being animated. |
| [SampleAnimationClip](AnimationMode.SampleAnimationClip.md) | Samples the AnimationClip for the GameObject and also records modified properties when in Animation mode. |
| [SamplePlayableGraph](AnimationMode.SamplePlayableGraph.md) | Samples the specified output index of a PlayableGraph and also records modified properties when in Animation mode. |
| [StartAnimationMode](AnimationMode.StartAnimationMode.md) | Starts the Animation mode. |
| [StopAnimationMode](AnimationMode.StopAnimationMode.md) | Stops the Animation mode and reverts any properties that were animated while in Animation mode. |
