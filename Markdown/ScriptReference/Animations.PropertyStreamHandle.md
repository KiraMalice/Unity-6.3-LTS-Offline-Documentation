---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.PropertyStreamHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.PropertyStreamHandle.html"
source_sha256: 69956e18efe3290c46706e959289f425aa2037fa8e2018b438f69a45aff47870
---

# PropertyStreamHandle

struct in
UnityEngine.Animations

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

## Declaration

```csharp

```

### Description

Handle for a [Component](Component.md) property on an object in the [AnimationStream](Animations.AnimationStream.md).

```csharp
using UnityEngine;
using UnityEngine.Playables;
using UnityEngine.Animations;

public struct PropertyStreamHandleJob : IAnimationJob
{
    public PropertyStreamHandle handleR;
    public PropertyStreamHandle handleG;
    public PropertyStreamHandle handleB;
    public Color color;

    public void ProcessRootMotion(AnimationStream stream)
    {
    }

    public void ProcessAnimation(AnimationStream stream)
    {
        // Set the new light color.
        handleR.SetFloat(stream, color.r);
        handleG.SetFloat(stream, color.g);
        handleB.SetFloat(stream, color.b);
    }
}

[RequireComponent(typeof(Animator))]
[RequireComponent(typeof(Light))]
public class PropertyStreamHandleExample : MonoBehaviour
{
    public Color color = Color.white;

    PlayableGraph m_Graph;
    AnimationScriptPlayable m_AnimationScriptPlayable;

    void Start()
    {
        var animator = GetComponent<Animator>();

        m_Graph = PlayableGraph.Create("PropertyStreamHandleExample");
        var output = AnimationPlayableOutput.Create(m_Graph, "output", animator);

        var animationJob = new PropertyStreamHandleJob();
        animationJob.handleR = animator.BindStreamProperty(gameObject.transform, typeof(Light), "m_Color.r");
        animationJob.handleG = animator.BindStreamProperty(gameObject.transform, typeof(Light), "m_Color.g");
        animationJob.handleB = animator.BindStreamProperty(gameObject.transform, typeof(Light), "m_Color.b");
        m_AnimationScriptPlayable = AnimationScriptPlayable.Create(m_Graph, animationJob);

        output.SetSourcePlayable(m_AnimationScriptPlayable);
        m_Graph.Play();
    }

    void Update()
    {
        var animationJob = m_AnimationScriptPlayable.GetJobData<PropertyStreamHandleJob>();
        animationJob.color = color;
        m_AnimationScriptPlayable.SetJobData(animationJob);
    }

    void OnDisable()
    {
        m_Graph.Destroy();
    }
}
```

Additional resources: [AnimatorJobExtensions.BindStreamProperty](Animations.AnimatorJobExtensions.BindStreamProperty.md), [TransformStreamHandle](Animations.TransformStreamHandle.md), [PropertySceneHandle](Animations.PropertySceneHandle.md), and [TransformSceneHandle](Animations.TransformSceneHandle.md).

### Public Methods

| Method | Description |
| --- | --- |
| [GetBool](Animations.PropertyStreamHandle.GetBool.md) | Gets the boolean property value from a stream. |
| [GetEntityId](Animations.PropertyStreamHandle.GetEntityId.md) | Gets the EntityId property value from a stream. |
| [GetFloat](Animations.PropertyStreamHandle.GetFloat.md) | Gets the float property value from a stream. |
| [GetInt](Animations.PropertyStreamHandle.GetInt.md) | Gets the integer property value from a stream. |
| [GetReadMask](Animations.PropertyStreamHandle.GetReadMask.md) | Gets the read mask of the property. |
| [IsResolved](Animations.PropertyStreamHandle.IsResolved.md) | Returns whether or not the handle is resolved. |
| [IsValid](Animations.PropertyStreamHandle.IsValid.md) | Returns whether or not the handle is valid. |
| [Resolve](Animations.PropertyStreamHandle.Resolve.md) | Resolves the handle. |
| [SetBool](Animations.PropertyStreamHandle.SetBool.md) | Sets the boolean property value into a stream. |
| [SetEntityId](Animations.PropertyStreamHandle.SetEntityId.md) | Sets the EntityId property value into a stream. |
| [SetFloat](Animations.PropertyStreamHandle.SetFloat.md) | Sets the float property value into a stream. |
| [SetInt](Animations.PropertyStreamHandle.SetInt.md) | Sets the integer property value into a stream. |
