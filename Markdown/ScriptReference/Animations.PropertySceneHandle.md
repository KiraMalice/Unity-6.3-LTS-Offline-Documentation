---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.PropertySceneHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.PropertySceneHandle.html"
source_sha256: a4d2a415bae49d6cb132ad0dba623701bf9fa8ed4a5d8e79d749ce4c075a892e
---

# PropertySceneHandle

struct in
UnityEngine.Animations

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

## Declaration

```csharp

```

### Description

Handle to read a [Component](Component.md) property on an object in the Scene.

PropertySceneHandle are read-only.

```csharp
using UnityEngine;
using UnityEngine.Playables;
using UnityEngine.Animations;

public struct PropertySceneHandleJob : IAnimationJob
{
    public PropertySceneHandle handleR;
    public PropertySceneHandle handleG;
    public PropertySceneHandle handleB;

    public void ProcessRootMotion(AnimationStream stream)
    {
    }

    public void ProcessAnimation(AnimationStream stream)
    {
        // Log the light color.
        var r = handleR.GetFloat(stream);
        var g = handleG.GetFloat(stream);
        var b = handleB.GetFloat(stream);
        Debug.LogFormat("Light color: (R: {0}, G: {1}, B: {2})", r, g, b);
    }
}

[RequireComponent(typeof(Animator))]
[RequireComponent(typeof(Light))]
public class PropertySceneHandleExample : MonoBehaviour
{
    public Light sceneLight;

    PlayableGraph m_Graph;
    AnimationScriptPlayable m_AnimationScriptPlayable;

    void Start()
    {
        if (sceneLight == null)
            return;

        var animator = GetComponent<Animator>();

        m_Graph = PlayableGraph.Create("PropertySceneHandleExample");
        var output = AnimationPlayableOutput.Create(m_Graph, "output", animator);

        var animationJob = new PropertySceneHandleJob();
        animationJob.handleR = animator.BindSceneProperty(sceneLight.transform, typeof(Light), "m_Color.r");
        animationJob.handleG = animator.BindSceneProperty(sceneLight.transform, typeof(Light), "m_Color.g");
        animationJob.handleB = animator.BindSceneProperty(sceneLight.transform, typeof(Light), "m_Color.b");
        m_AnimationScriptPlayable = AnimationScriptPlayable.Create(m_Graph, animationJob);

        output.SetSourcePlayable(m_AnimationScriptPlayable);
        m_Graph.Play();
    }

    void OnDisable()
    {
        if (sceneLight == null)
            return;

        m_Graph.Destroy();
    }
}
```

Additional resources: [AnimatorJobExtensions.BindSceneProperty](Animations.AnimatorJobExtensions.BindSceneProperty.md), [TransformSceneHandle](Animations.TransformSceneHandle.md), [PropertyStreamHandle](Animations.PropertyStreamHandle.md), and [TransformStreamHandle](Animations.TransformStreamHandle.md).

### Public Methods

| Method | Description |
| --- | --- |
| [GetBool](Animations.PropertySceneHandle.GetBool.md) | Gets the boolean property value from an object in the Scene. |
| [GetEntityId](Animations.PropertySceneHandle.GetEntityId.md) | Gets the EntityId property value from an object in the Scene. |
| [GetFloat](Animations.PropertySceneHandle.GetFloat.md) | Gets the float property value from an object in the Scene. |
| [GetInt](Animations.PropertySceneHandle.GetInt.md) | Gets the integer property value from an object in the Scene. |
| [IsResolved](Animations.PropertySceneHandle.IsResolved.md) | Returns whether or not the handle is resolved. |
| [IsValid](Animations.PropertySceneHandle.IsValid.md) | Returns whether or not the handle is valid. |
| [Resolve](Animations.PropertySceneHandle.Resolve.md) | Resolves the handle. |
