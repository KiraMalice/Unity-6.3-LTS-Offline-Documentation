---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator.html"
source_sha256: 2b9cd117edc8c0666189c2acb7fd15518a3c2f187ed1d532b5ecb51cf0fd1685
---

# Animator

class in
UnityEngine

/

Inherits from:[Behaviour](Behaviour.md)

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp

```

### Description

Manages, controls, and evaluates the animation of a GameObject.

The Animator is the main [Component](Component.md) in the Mecanim animation system. The Animator evaluates [Animation Clips](AnimationClip.md) and manages [Animator States](Animations.AnimatorState.md) in [Animator State Machines](Animations.AnimatorStateMachine.md).  
  
**Control the Animator with an AnimatorController**  
  
Typically, you configure an Animator with an [AnimatorController](Animations.AnimatorController.md) asset. This asset determines which animation plays. To learn how to build an [AnimatorController](Animations.AnimatorController.md), consult [Animator Controller](../Manual/class-AnimatorController.md).
Once configured with an [AnimatorController](Animations.AnimatorController.md), you can influence the flow of the state machine through the following methods:

- Use [Animator.SetFloat](Animator.SetFloat.md), [Animator.SetInteger](Animator.SetInteger.md), [Animator.SetBool](Animator.SetBool.md), or [Animator.SetTrigger](Animator.SetTrigger.md), through AnimatorControllerProperty, to trigger an [AnimatorController](Animations.AnimatorController.md) transition.
- Use [Animator.Play](Animator.Play.md), [Animator.PlayInFixedTime](Animator.PlayInFixedTime.md), Animator.Crossfade, or [Animator.CrossFadeInFixedTime](Animator.CrossFadeInFixedTime.md) to force the [AnimatorController](Animations.AnimatorController.md) to a specific state.
- Use [Animator.SetLayerWeight](Animator.SetLayerWeight.md) to modify the weight of an [AnimatorControllerLayer](Animations.AnimatorControllerLayer.md).

For more advanced use cases, you can control an Animator with the [Playables API](../Manual/Playables.md).   
  
**Animator execution**  
  
By default, an Animator evaluates on each frame, following [Time.deltaTime](Time-deltaTime.md). On a frame where none of the paired [Renderers](Renderer.md) are visible, the Animator only updates the position of the root GameObject. No other transforms or component properties are updated.
To change this default behavior, use one of the following methods:

- Use [Animator.updateMode](Animator-updateMode.md) to choose how the Animator updates.
- Use [Animator.cullingMode](Animator-cullingMode.md) to select what the Animator updates when none of the associated Renderers are visible.
- Use [Animator.Update](Animator.Update.md) to evaluate the Animator immediately. This is independent of the update mode.

**Root Motion**
  
  
Root Motion refers to the cumulative displacement of a GameObject hierarchy. For more information, consult [How Root Motion works](../Manual/RootMotion.md).  
  
When [Animator.applyRootMotion](Animator-applyRootMotion.md) is true, the Animator does the following on each frame:   
  
 - Automatically calculates the displacement of the Root joint for the frame.
- Adds this displacement to the position and rotation of the GameObject with the Animator Component.
For information on how to override this behavior, consult [Scripting Root Motion](../Manual/ScriptingRootMotion.md).  
  
**Generic and Humanoid animation**  
  
The Animator evaluates two types of [Animation Clips](AnimationClip.md): Generic and Humanoid.   
  
A Generic animation clip contains multiple animation curves where each curve animates a property of either a [Transform](Transform.md) or a [MonoBehaviour](MonoBehaviour.md). A Generic clip is authored for and animates a specific [GameObject](GameObject.md) hierarchy. If you attempt to use a Generic clip on a different [GameObject](GameObject.md) hierarchy, it might not play back as expected.  
  
A Humanoid animation clip is designed for human or human-like bipedal [GameObject](GameObject.md) hierarchies. To use a Humanoid clip on a bipedal [GameObject](GameObject.md) hierarchy, you must configure an Animator with a [Humanoid Avatar](../Manual/AvatarCreationandSetup.md).  
  
You can reuse the same Humanoid clip on any Animator configured with a Humanoid [Avatar](Avatar.md) to reduce runtime memory usage and build size. However, this increases CPU usage. Expect a 15 to 20 percent increase in the time spent animating a GameObject hierarchy when evaluating Humanoid AnimationClips.  
  
To determine if the benefits of using Humanoid clips is worth the cost in CPU peformance, perform your own experiments on your target platforms.  
  
It is recommended that you exclusively use Humanoid clips or Generic clips.  
  
**Inverse Kinematics**  
  
The Animator class includes inverse kinematics methods that you can use to configure dynamic interactions between a humanoid and scene objects. Consult [Inverse Kinematics](../Manual/InverseKinematics.md) for steps and an example.  
  
**SetTarget**  
  
When you want a character to interact with an object that is too far to reach with inverse kinematics, use [Animator.SetTarget](Animator.SetTarget.md) to adjust the position and rotation of a character over time to ensure its hand or foot reaches the object.  
  
**Bindings and performance**  
  
To track the properties that an Animator must write to, the Animator Component builds an internal collection of bindings. Each binding is built from the [EditorCurveBinding](EditorCurveBinding.md) of each [AnimationClip](AnimationClip.md) associated with the Animator through assets and custom graphs.   
  
From this collection of bindings, the Animator builds an internal [AnimationStream](Animations.AnimationStream.md) which defines the size of the buffers to allocate for [AnimationClip](AnimationClip.md) evaluation.   
  
After an Animator allocates its buffers, it iterates through each binding and searches for the appropriate [Component](Component.md) in the corresponding [GameObject](GameObject.md) hierarchy. The Animator keeps a reference to each binding so it can be written to in subsequent frames.  
  
This operation is called Rebinding, and it can be triggered by different events:

- First initialization of the Animator Component when loading a [Scene](SceneManagement.Scene.md) or instantiating a Prefab.
- Changing the [AnimatorController](Animations.AnimatorController.md) or [AnimatorOverrideController](AnimatorOverrideController.md) in [Animator.runtimeAnimatorController](Animator-runtimeAnimatorController.md).
- Making changes to an [AnimatorOverrideController](AnimatorOverrideController.md) set in [Animator.runtimeAnimatorController](Animator-runtimeAnimatorController.md).
- Making changes to a [PlayableGraph](Playables.PlayableGraph.md) connected to the Animator.
- Manually invoking [Animator.Rebind](Animator.Rebind.md).
- Enabling the [GameObject](GameObject.md) to which the Animator Component is attached.

**Avoid and minimize Rebind**
  
  
Use the following strategies to avoid and minimize the occurrence of the Rebind operation:

- The [AnimatorController](Animations.AnimatorController.md) asset is already optimized to create a known set of bindings at Edit time. The Rebind operation, triggered by changes to [Animator.runtimeAnimatorController](Animator-runtimeAnimatorController.md), only needs to bind the properties of the [AnimationStream](Animations.AnimationStream.md) with scene objects. If you need to change the [AnimationClips](AnimationClip.md) that the Animator evaluates during runtime, then switching to a new [AnimatorController](Animations.AnimatorController.md) asset is the strategy which will incur the smallest Rebind cost. Note that this will reset the state of the state machine to the default state(s) of the new AnimatorController.
- Prioritize prebuilt [AnimatorOverrideControllers](AnimatorOverrideController.md) over dynamically built ones. Use an Animator Override Controller asset to change clips at runtime without resetting the state of the state machine. If you use an Animator Override Controller built at Edit time, the Rebind operation has the same cost as changing an [AnimatorController](Animations.AnimatorController.md). If you dynamically build an [AnimatorController](Animations.AnimatorController.md) at Runtime, the Rebind operation iterates over each clip in the [AnimatorOverrideController](AnimatorOverrideController.md) because the bindings are unknown.
- [PlayableGraphs](Playables.PlayableGraph.md) execute a Rebind operation after every change to the graph, and large graphs have a significant Rebind cost. There are two optimization strategies you can apply: either maintain a small graph and update it as needed, or build a large graph and avoid changes as much as possible. Performance depends on the complexity of both your clips and your graph; experiment to determine which strategy is better suited for your use case.
- If you disable a [GameObject](GameObject.md) for pooling purposes, the Animator performs the Rebind operation when the GameObject is activated again. This might cancel the performance gained by pooling. It is recommended that you disable the components on a [GameObject](GameObject.md) instead of disabling the [GameObject](GameObject.md) itself. When you disable an Animator, it pauses evaluation but keeps the internal state intact.
- When you add a new GameObject to a hierarchy associated with an Animator Component, you must manually invoke [Animator.Rebind](Animator.Rebind.md) so that the Animator recognizes and is able to write to the new GameObject. If you add many new GameObjects, it is recommended that you add the GameObjects first and invoke [Animator.Rebind](Animator.Rebind.md) once instead of invoking this method multiple times.

**Default values**  
  
You can [configure states to write default values](../Manual/class-State.md) in the [AnimatorController](Animations.AnimatorController.md). When you enable [AnimatorState.writeDefaultValues](Animations.AnimatorState-writeDefaultValues.md) and evaluate an [AnimatorState](Animations.AnimatorState.md), the Animator writes the default values for the properties that are not animated by the Animation Clips of that state.   
  
These default values are collected from the Scene when the Animator is first initialized and whenever a Rebind operation completes. If a Rebind occurs during evaluation, the Animator collects the current state of the properties in the scene as new default values. This might lead to problematic results because the new default values might be arbitrary.   
  
If you want to perform a Rebind operation and some of the states in your [AnimatorController](Animations.AnimatorController.md) rely on default values, use [Animator.writeDefaultValuesOnDisable](Animator-writeDefaultValuesOnDisable.md) to ensure that the Animator restores all animated properties from their original values. This ensures consistent default values across the lifetime of the Animator component.  
  
However, writing default values back to the Scene also has a performance costs. If you are experiencing performance issues, consider not relying on default values or avoiding the Rebind operation.  
  
You can also manually restore the default values of animated properties with [Animator.WriteDefaultValues](Animator.WriteDefaultValues.md).  
  
**Recording system**  
  
The Animator includes a recording system that you can use to record and play back a maximum of ten thousand frames of animated properties. Consult [Animator.StartRecording](Animator.StartRecording.md) and [Animator.StartPlayback](Animator.StartPlayback.md) for more information.  
  
**Other performance considerations**  
  
The Mecanim Animation System is complex. The choices that you make can affect the performance of your game. The following lists some things you should consider when you design your game:

- The Rebind operation is resource intensive and might lead to CPU spikes. Use a single AnimatorController and avoid Rebind operations as much as possible. This generally results in more stable performance.
- When you use an AnimatorController, Unity evaluates each non-synchronized state machine at every frame. This includes layers set to a weight of zero. To improve performance, avoid unused AnimatorController layers.
- The Mecanim Animation System evaluates and updates Animator Components using parallel execution which divides the workload across multiple CPU cores. When you use [Animator.Update](Animator.Update.md) to manually evaluate an Animator Component, Mecanim does not use parallel execution. To manually control the execution and benefit from parallel evaluation, bundle together multiple Animators in a [PlayableGraph](Playables.PlayableGraph.md) and manually update the [PlayableGraph](Playables.PlayableGraph.md). This takes advantage of parallel execution while still maintaining manual control.
- Unity's [Transform](Transform.md) System only allows a single thread to write to a [Transform](Transform.md) hierarchy (a Root GameObject and its children) at a time. If you group multiple Animators under the same root [GameObject](GameObject.md), this prevents Mecanim from taking advantage of multi-threading when parallel updating [Transforms](Transform.md) and might result in reduced performance. It is recommended that you avoid grouping Animators in hierarchies of GameObjects, unless necessary for parenting reasons.
- [StateMachineBehaviour](StateMachineBehaviour.md) introduces multiple synchronization points with the main thread. In some cases, callbacks can prevent parallel evaluation of multiple state machines. To avoid this issue, use [StateMachineBehaviour](StateMachineBehaviour.md) sparingly.
- To maintain determinism, the Animator writes every animated property at every frame regardless of whether the property value has changed. This can cause known performance issues when animating [RectTransform](RectTransform.md) components. To avoid these issues, use the [Animation](Animation.md) Component to animate [RectTransform](RectTransform.md).
- Since the AnimatorController is a state machine, it continuously evaluates whether transitions must be taken. This evaluation occurs even when the AnimatorController reaches the end of the current state. This means that an idle Animator consumes CPU. For single-shot animations, and for GameObjects that are rarely animated, use the [Animation](Animation.md) Component or the [Playables API](../Manual/Playables.md).
- The Humanoid system has a performance overhead. To avoid this overhead, use Generic animations wherever possible.```

### Properties

| Property | Description |
| --- | --- |
| [angularVelocity](Animator-angularVelocity.md) | Gets the avatar angular velocity for the last evaluated frame. |
| [animatePhysics](Animator-animatePhysics.md) | When enabled, the physics system uses animated transforms from GameObjects with kinematic Rigidbody components to influence other GameObjects. |
| [applyRootMotion](Animator-applyRootMotion.md) | Should root motion be applied? |
| [avatar](Animator-avatar.md) | Gets/Sets the current Avatar. |
| [avatarRoot](Animator-avatarRoot.md) | Returns the Avatar root Transform. |
| [bodyPosition](Animator-bodyPosition.md) | The position of the body center of mass. |
| [bodyRotation](Animator-bodyRotation.md) | The rotation of the body center of mass. |
| [cullingMode](Animator-cullingMode.md) | Controls culling of this Animator component. |
| [deltaPosition](Animator-deltaPosition.md) | Gets the avatar delta position for the last evaluated frame. |
| [deltaRotation](Animator-deltaRotation.md) | Gets the avatar delta rotation for the last evaluated frame. |
| [feetPivotActive](Animator-feetPivotActive.md) | Blends pivot point between body center of mass and feet pivot. |
| [fireEvents](Animator-fireEvents.md) | Sets whether the Animator sends events of type AnimationEvent. |
| [gravityWeight](Animator-gravityWeight.md) | The current gravity weight based on current animations that are played. |
| [hasBoundPlayables](Animator-hasBoundPlayables.md) | Returns true if Animator has any playables assigned to it. |
| [hasRootMotion](Animator-hasRootMotion.md) | Returns true if the current rig has root motion. |
| [hasTransformHierarchy](Animator-hasTransformHierarchy.md) | Returns true if the object has a transform hierarchy. |
| [humanScale](Animator-humanScale.md) | Returns the scale of the current Avatar for a humanoid rig, (1 by default if the rig is generic). |
| [isHuman](Animator-isHuman.md) | Returns true if the current rig is humanoid, false if it is generic. |
| [isInitialized](Animator-isInitialized.md) | Returns whether the animator is initialized successfully. |
| [isMatchingTarget](Animator-isMatchingTarget.md) | If automatic matching is active. |
| [isOptimizable](Animator-isOptimizable.md) | Returns true if the current rig is optimizable with AnimatorUtility.OptimizeTransformHierarchy. |
| [keepAnimatorStateOnDisable](Animator-keepAnimatorStateOnDisable.md) | Controls the behaviour of the Animator component when a GameObject is inactive. |
| [layerCount](Animator-layerCount.md) | Returns the number of layers in the controller. |
| [layersAffectMassCenter](Animator-layersAffectMassCenter.md) | Additional layers affects the center of mass. |
| [leftFeetBottomHeight](Animator-leftFeetBottomHeight.md) | Get left foot bottom height. |
| [parameterCount](Animator-parameterCount.md) | Returns the number of parameters in the controller. |
| [parameters](Animator-parameters.md) | The AnimatorControllerParameter list used by the animator. (Read Only) |
| [pivotPosition](Animator-pivotPosition.md) | Get the current position of the pivot. |
| [pivotWeight](Animator-pivotWeight.md) | Gets the pivot weight. |
| [playableGraph](Animator-playableGraph.md) | The PlayableGraph created by the Animator. |
| [playbackTime](Animator-playbackTime.md) | Sets the playback position in the recording buffer. |
| [recorderMode](Animator-recorderMode.md) | Gets the mode of the Animator recorder. |
| [recorderStartTime](Animator-recorderStartTime.md) | Start time of the first frame of the buffer relative to the frame at which StartRecording was called. |
| [recorderStopTime](Animator-recorderStopTime.md) | End time of the recorded clip relative to when StartRecording was called. |
| [rightFeetBottomHeight](Animator-rightFeetBottomHeight.md) | Get right foot bottom height. |
| [rootPosition](Animator-rootPosition.md) | The root position, the position of the game object. |
| [rootRotation](Animator-rootRotation.md) | The root rotation, the rotation of the game object. |
| [runtimeAnimatorController](Animator-runtimeAnimatorController.md) | The runtime representation of AnimatorController that controls the Animator. |
| [speed](Animator-speed.md) | The playback speed of the Animator. 1 is normal playback speed. |
| [stabilizeFeet](Animator-stabilizeFeet.md) | Automatic stabilization of feet during transition and blending. |
| [targetPosition](Animator-targetPosition.md) | Returns the position of the target specified by SetTarget. |
| [targetRotation](Animator-targetRotation.md) | Returns the rotation of the target specified by SetTarget. |
| [updateMode](Animator-updateMode.md) | Specifies the update mode of the Animator. |
| [velocity](Animator-velocity.md) | Gets the avatar velocity for the last evaluated frame. |
| [writeDefaultValuesOnDisable](Animator-writeDefaultValuesOnDisable.md) | Specifies whether playable graph values are reset or preserved when the Animator is disabled. |

### Public Methods

| Method | Description |
| --- | --- |
| [ApplyBuiltinRootMotion](Animator.ApplyBuiltinRootMotion.md) | Apply the default Root Motion. |
| [CrossFade](Animator.CrossFade.md) | Creates a crossfade from the current state to any other state using normalized times. |
| [CrossFadeInFixedTime](Animator.CrossFadeInFixedTime.md) | Creates a crossfade from the current state to any other state using times in seconds. |
| [GetAnimatorTransitionInfo](Animator.GetAnimatorTransitionInfo.md) | Returns an AnimatorTransitionInfo with the informations on the current transition. |
| [GetBehaviour](Animator.GetBehaviour.md) | Returns the first StateMachineBehaviour that matches type T or is derived from T. Returns null if none are found. |
| [GetBehaviours](Animator.GetBehaviours.md) | Returns all StateMachineBehaviour that match type T or are derived from T. Returns null if none are found. |
| [GetBoneTransform](Animator.GetBoneTransform.md) | Retrieves the Transform mapped to a human bone based on its id. |
| [GetBool](Animator.GetBool.md) | Returns the value of the given boolean parameter. |
| [GetCurrentAnimatorClipInfo](Animator.GetCurrentAnimatorClipInfo.md) | Returns an array of all the AnimatorClipInfo in the current state of the given layer. |
| [GetCurrentAnimatorClipInfoCount](Animator.GetCurrentAnimatorClipInfoCount.md) | Returns the number of AnimatorClipInfo in the current state. |
| [GetCurrentAnimatorStateInfo](Animator.GetCurrentAnimatorStateInfo.md) | Returns an AnimatorStateInfo with the information on the current state. |
| [GetFloat](Animator.GetFloat.md) | Returns the value of the given float parameter. |
| [GetIKHintPosition](Animator.GetIKHintPosition.md) | Gets the position of an IK hint. |
| [GetIKHintPositionWeight](Animator.GetIKHintPositionWeight.md) | Gets the translative weight of an IK Hint (0 = at the original animation before IK, 1 = at the hint). |
| [GetIKPosition](Animator.GetIKPosition.md) | Gets the position of an IK goal. |
| [GetIKPositionWeight](Animator.GetIKPositionWeight.md) | Gets the translative weight of an IK goal (0 = at the original animation before IK, 1 = at the goal). |
| [GetIKRotation](Animator.GetIKRotation.md) | Gets the rotation of an IK goal. |
| [GetIKRotationWeight](Animator.GetIKRotationWeight.md) | Gets the rotational weight of an IK goal (0 = rotation before IK, 1 = rotation at the IK goal). |
| [GetInteger](Animator.GetInteger.md) | Returns the value of the given integer parameter. |
| [GetLayerIndex](Animator.GetLayerIndex.md) | Returns the index of the animation layer with the given name. |
| [GetLayerName](Animator.GetLayerName.md) | Returns the layer name. |
| [GetLayerWeight](Animator.GetLayerWeight.md) | Returns the weight of the layer at the specified index. |
| [GetNextAnimatorClipInfo](Animator.GetNextAnimatorClipInfo.md) | Returns an array of all the AnimatorClipInfo in the next state of the given layer. |
| [GetNextAnimatorClipInfoCount](Animator.GetNextAnimatorClipInfoCount.md) | Returns the number of AnimatorClipInfo in the next state. |
| [GetNextAnimatorStateInfo](Animator.GetNextAnimatorStateInfo.md) | Returns an AnimatorStateInfo with the information on the next state. |
| [GetParameter](Animator.GetParameter.md) | Obtains a reference to the AnimatorControllerParameter at the given index. |
| [HasState](Animator.HasState.md) | Returns true if the state exists in this layer, false otherwise. |
| [InterruptMatchTarget](Animator.InterruptMatchTarget.md) | Interrupts the automatic target matching. |
| [IsInTransition](Animator.IsInTransition.md) | Returns true if there is a transition on the given layer, false otherwise. |
| [IsParameterControlledByCurve](Animator.IsParameterControlledByCurve.md) | Returns true if the parameter is controlled by a curve, false otherwise. |
| [MatchTarget](Animator.MatchTarget.md) | Automatically adjust the GameObject position and rotation. |
| [Play](Animator.Play.md) | Plays a state. |
| [PlayInFixedTime](Animator.PlayInFixedTime.md) | Plays a state. |
| [Rebind](Animator.Rebind.md) | Rebind all the animated properties and mesh data with the Animator. |
| [ResetControllerState](Animator.ResetControllerState.md) | Resets the AnimatorController to its default state. |
| [ResetTrigger](Animator.ResetTrigger.md) | Resets the value of the given trigger parameter. |
| [SetBoneLocalRotation](Animator.SetBoneLocalRotation.md) | Sets local rotation of a human bone during a IK pass. |
| [SetBool](Animator.SetBool.md) | Sets the value of the given boolean parameter. |
| [SetFloat](Animator.SetFloat.md) | Send float values to the Animator to affect transitions. |
| [SetIKHintPosition](Animator.SetIKHintPosition.md) | Sets the position of an IK hint. |
| [SetIKHintPositionWeight](Animator.SetIKHintPositionWeight.md) | Sets the translative weight of an IK hint (0 = at the original animation before IK, 1 = at the hint). |
| [SetIKPosition](Animator.SetIKPosition.md) | Sets the position of an IK goal. |
| [SetIKPositionWeight](Animator.SetIKPositionWeight.md) | Sets the translative weight of an IK goal (0 = at the original animation before IK, 1 = at the goal). |
| [SetIKRotation](Animator.SetIKRotation.md) | Sets the rotation of an IK goal. |
| [SetIKRotationWeight](Animator.SetIKRotationWeight.md) | Sets the rotational weight of an IK goal (0 = rotation before IK, 1 = rotation at the IK goal). |
| [SetInteger](Animator.SetInteger.md) | Sets the value of the given integer parameter. |
| [SetLayerWeight](Animator.SetLayerWeight.md) | Changes the weight of the layer at a specific index. |
| [SetLookAtPosition](Animator.SetLookAtPosition.md) | Sets the look at position for a character during animations. |
| [SetLookAtWeight](Animator.SetLookAtWeight.md) | Set look at weights. |
| [SetTarget](Animator.SetTarget.md) | Sets an AvatarTarget and a targetNormalizedTime for the current state. |
| [SetTrigger](Animator.SetTrigger.md) | Sets the value of the given trigger parameter. |
| [StartPlayback](Animator.StartPlayback.md) | Sets the animator in playback mode. |
| [StartRecording](Animator.StartRecording.md) | Sets the animator in recording mode, and allocates a circular buffer of size frameCount. |
| [StopPlayback](Animator.StopPlayback.md) | Stops the animator playback mode. When playback stops, the avatar resumes getting control from game logic. |
| [StopRecording](Animator.StopRecording.md) | Stops animator record mode. |
| [Update](Animator.Update.md) | Evaluates the animator based on deltaTime. |
| [WriteDefaultValues](Animator.WriteDefaultValues.md) | Forces a write of the default values stored in the animator. |

### Static Methods

| Method | Description |
| --- | --- |
| [StringToHash](Animator.StringToHash.md) | Generates a parameter id from a string. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [enabled](Behaviour-enabled.md) | True if this Behaviour is enabled, otherwise false. |
| [isActiveAndEnabled](Behaviour-isActiveAndEnabled.md) | Checks whether a component is enabled, attached to a GameObject that is active in the hierarchy, and the component's OnEnable has been called. |
| [gameObject](Component-gameObject.md) | The game object this component is attached to. A component is always attached to a game object. |
| [tag](Component-tag.md) | The tag of this game object. |
| [transform](Component-transform.md) | The Transform attached to this GameObject. |
| [transformHandle](Component-transformHandle.md) | The TransformHandle of this GameObject. |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [BroadcastMessage](Component.BroadcastMessage.md) | Calls the method named methodName on every MonoBehaviour in this game object or any of its children. |
| [CompareTag](Component.CompareTag.md) | Checks the GameObject's tag against the defined tag. |
| [GetComponent](Component.GetComponent.md) | Gets a reference to a component of type T on the same GameObject as the component specified. |
| [GetComponentInChildren](Component.GetComponentInChildren.md) | Gets a reference to a component of type T on the same GameObject as the component specified, or any child of the GameObject. |
| [GetComponentIndex](Component.GetComponentIndex.md) | Gets the index of the component on its parent GameObject. |
| [GetComponentInParent](Component.GetComponentInParent.md) | Gets a reference to a component of type T on the same GameObject as the component specified, or any parent of the GameObject. |
| [GetComponents](Component.GetComponents.md) | Gets references to all components of type T on the same GameObject as the component specified. |
| [GetComponentsInChildren](Component.GetComponentsInChildren.md) | Gets references to all components of type T on the same GameObject as the component specified, and any child of the GameObject. |
| [GetComponentsInParent](Component.GetComponentsInParent.md) | Gets references to all components of type T on the same GameObject as the component specified, and any parent of the GameObject. |
| [SendMessage](Component.SendMessage.md) | Calls the method named methodName on every MonoBehaviour in this game object. |
| [SendMessageUpwards](Component.SendMessageUpwards.md) | Calls the method named methodName on every MonoBehaviour in this game object and on every ancestor of the behaviour. |
| [TryGetComponent](Component.TryGetComponent.md) | Gets the component of the specified type, if it exists. |
| [GetHashCode](Object.GetHashCode.md) | Returns the hash code for the object. |
| [GetInstanceID](Object.GetInstanceID.md) | Gets the instance ID of the object. |
| [ToString](Object.ToString.md) | Returns the name of the object. |

### Static Methods

| Method | Description |
| --- | --- |
| [Destroy](Object.Destroy.md) | Removes a GameObject, component, or asset. |
| [DestroyImmediate](Object.DestroyImmediate.md) | Destroys the specified object immediately. Use with caution and in Edit mode only. |
| [DontDestroyOnLoad](Object.DontDestroyOnLoad.md) | Do not destroy the target Object when loading a new Scene. |
| [FindAnyObjectByType](Object.FindAnyObjectByType.md) | Retrieves any active loaded object of Type T. |
| [FindFirstObjectByType](Object.FindFirstObjectByType.md) | Retrieves the first active loaded object of Type type. |
| [FindObjectsByType](Object.FindObjectsByType.md) | Retrieves a list of all loaded objects of Type type and sorts the results according to sortMode. |
| [Instantiate](Object.Instantiate.md) | Clones the object original and returns the clone. |
| [InstantiateAsync](Object.InstantiateAsync.md) | Captures a snapshot of the original object that's related to another GameObject and obtains an AsyncInstantiateOperation instance of the resulting objects. |

### Operators

| Operator | Description |
| --- | --- |
| [bool](Object-operator_Object.md) | Determines whether the object exists. |
| [operator !=](Object-operator_ne.md) | Compares if two objects refer to a different object. |
| [operator ==](Object-operator_eq.md) | Compares two object references to see if they refer to the same object. |
