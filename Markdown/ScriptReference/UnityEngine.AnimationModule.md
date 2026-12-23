---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UnityEngine.AnimationModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UnityEngine.AnimationModule.html"
source_sha256: a460c88d3cbaf22c31706b3a38c8c4a5dfca0c56add18e2da2ed10bec8fc7064
---

# UnityEngine.AnimationModule

## Declaration

```csharp

```

### Description

The Animation module implements Unity's animation system.

### Classes

| Class | Description |
| --- | --- |
| [AimConstraint](Animations.AimConstraint.md) | Constrains the orientation of a GameObject based on the position of one or more sources. |
| [Animation](Animation.md) | The animation component is used to play back animations. |
| [AnimationClip](AnimationClip.md) | Provides an asset that assigns animation curves to animatable properties. |
| [AnimationEvent](AnimationEvent.md) | AnimationEvent lets you call a script function similar to SendMessage as part of playing back an animation. |
| [AnimationPlayableBinding](Animations.AnimationPlayableBinding.md) | A PlayableBinding that contains information representing an AnimationPlayableOutput. |
| [AnimationPlayableOutputExtensions](Experimental.Animations.AnimationPlayableOutputExtensions.md) | Static class providing experimental extension methods for AnimationPlayableOutput . |
| [AnimationPlayableUtilities](Playables.AnimationPlayableUtilities.md) | Implements high-level utility methods to simplify use of the Playable API with Animations. |
| [AnimationSceneHandleUtility](Animations.AnimationSceneHandleUtility.md) | Static class providing utility functions for animation scene handles. |
| [AnimationState](AnimationState.md) | The AnimationState gives full control over animation blending. |
| [AnimationStreamHandleUtility](Animations.AnimationStreamHandleUtility.md) | Static class providing utility functions for animation stream handles. |
| [Animator](Animator.md) | Manages, controls, and evaluates the animation of a GameObject. |
| [AnimatorControllerParameter](AnimatorControllerParameter.md) | Used to communicate between scripting and an AnimatorController. |
| [AnimatorJobExtensions](Animations.AnimatorJobExtensions.md) | Static class providing extension methods for Animator and the animation C# jobs. |
| [AnimatorOverrideController](AnimatorOverrideController.md) | Interface to control Animator Override Controller. |
| [AnimatorUtility](AnimatorUtility.md) | Various utilities for animator manipulation. |
| [Avatar](Avatar.md) | The avatar asset describes the mapping of the character in the Animator. |
| [AvatarBuilder](AvatarBuilder.md) | Class to build avatars from user scripts. |
| [AvatarMask](AvatarMask.md) | AvatarMask is used to mask out humanoid body parts and transforms. |
| [DiscreteEvaluationAttribute](Animations.DiscreteEvaluationAttribute.md) | Use this attribute to indicate that a property will be evaluated as a discrete value during animation playback. |
| [GenericBindingUtility](Animations.GenericBindingUtility.md) | Animation utility functions for reading and writing values from Unity components. |
| [HumanPoseHandler](HumanPoseHandler.md) | Use this class to create, read, and write the HumanPose for a humanoid avatar skeleton hierarchy or an avatar pose. |
| [HumanTrait](HumanTrait.md) | Details of all the human bone and muscle types defined by Mecanim. |
| [LookAtConstraint](Animations.LookAtConstraint.md) | Constrains the orientation of a GameObject based on the position of one or more sources. |
| [Motion](Motion.md) | Stores a reference to an animation asset associated with a State Machine state. |
| [NotKeyableAttribute](Animations.NotKeyableAttribute.md) | Use this attribute in a script to mark a property as non-animatable. |
| [ParentConstraint](Animations.ParentConstraint.md) | Constrains the transformation of a GameObject based on the position and rotation of one or more sources. |
| [PositionConstraint](Animations.PositionConstraint.md) | Constrains the position of a GameObject based on the position of one or more sources. |
| [RotationConstraint](Animations.RotationConstraint.md) | Constrains the rotation of a GameObject based on the rotation of one or more sources. |
| [RuntimeAnimatorController](RuntimeAnimatorController.md) | A representation of the Animator Controller, optimized for runtime. |
| [ScaleConstraint](Animations.ScaleConstraint.md) | Constrains the scale of a GameObject based on the scale of one or more sources. |
| [SharedBetweenAnimatorsAttribute](SharedBetweenAnimatorsAttribute.md) | The SharedBetweenAnimatorsAttribute specifies that this StateMachineBehaviour is instantiated only once and shared by all Animator instances. This attribute reduces the memory footprint for each controller instance. |
| [StateMachineBehaviour](StateMachineBehaviour.md) | StateMachineBehaviour is a component that you add to a state machine state. It is the base class that a script must derive from. |

### Structs

| Struct | Description |
| --- | --- |
| [AnimationClipPlayable](Animations.AnimationClipPlayable.md) | A Playable that controls an AnimationClip. |
| [AnimationHumanStream](Animations.AnimationHumanStream.md) | The humanoid stream of animation data passed from one Playable to another. |
| [AnimationLayerMixerPlayable](Animations.AnimationLayerMixerPlayable.md) | An implementation of IPlayable that controls an animation layer mixer. |
| [AnimationMixerPlayable](Animations.AnimationMixerPlayable.md) | An implementation of IPlayable that controls an animation mixer. |
| [AnimationPlayableOutput](Animations.AnimationPlayableOutput.md) | A IPlayableOutput implementation that connects the PlayableGraph to an Animator in the Scene. |
| [AnimationScriptPlayable](Animations.AnimationScriptPlayable.md) | A Playable that can run a custom, multi-threaded animation job. |
| [AnimationStream](Animations.AnimationStream.md) | The stream of animation data passed from one Playable to another. |
| [AnimatorClipInfo](AnimatorClipInfo.md) | Information about clip being played and blended by the Animator. |
| [AnimatorControllerPlayable](Animations.AnimatorControllerPlayable.md) | An implementation of IPlayable that controls an animation RuntimeAnimatorController. |
| [AnimatorStateInfo](AnimatorStateInfo.md) | Runtime information on the current or next animation state, managed by an Animator. |
| [AnimatorTransitionInfo](AnimatorTransitionInfo.md) | Information about the current transition on a specific state machine layer. |
| [BoundProperty](Animations.BoundProperty.md) | A BoundProperty is a safe handle to read and write value in a generic way from any Unity components. |
| [ConstraintSource](Animations.ConstraintSource.md) | Represents a weighted position that can be used in a constraint. |
| [GenericBinding](Animations.GenericBinding.md) | Defines an animatable property on a Unity Component. |
| [HumanBone](HumanBone.md) | The mapping between a bone in the model and the conceptual bone in the Mecanim human anatomy. |
| [HumanDescription](HumanDescription.md) | Class that holds humanoid avatar parameters to pass to the AvatarBuilder.BuildHumanAvatar function. |
| [HumanLimit](HumanLimit.md) | This class stores the rotation limits that define the muscle for a single human bone. |
| [HumanPose](HumanPose.md) | Retargetable humanoid pose. |
| [MatchTargetWeightMask](MatchTargetWeightMask.md) | Use this struct to specify the position and rotation weight mask for Animator.MatchTarget. |
| [MuscleHandle](Animations.MuscleHandle.md) | Handle for a muscle in the AnimationHumanStream. |
| [PropertySceneHandle](Animations.PropertySceneHandle.md) | Handle to read a Component property on an object in the Scene. |
| [PropertyStreamHandle](Animations.PropertyStreamHandle.md) | Handle for a Component property on an object in the AnimationStream. |
| [SkeletonBone](SkeletonBone.md) | Details of the Transform name mapped to the skeleton bone of a model and its default position and rotation in the T-pose. |
| [TransformSceneHandle](Animations.TransformSceneHandle.md) | Handle to read position, rotation and scale of an object in the Scene. |
| [TransformStreamHandle](Animations.TransformStreamHandle.md) | Position, rotation and scale of an object in the AnimationStream. |

### Enumerations

| Enumeration | Description |
| --- | --- |
| [AnimationBlendMode](AnimationBlendMode.md) | Used by Animation.Play function. |
| [AnimationCullingType](AnimationCullingType.md) | This enum controlls culling of Animation component. |
| [AnimationStreamSource](Experimental.Animations.AnimationStreamSource.md) | Describes how an AnimationStream is initialized |
| [AnimationUpdateMode](AnimationUpdateMode.md) | The update mode of the Animation component. |
| [AnimatorControllerParameterType](AnimatorControllerParameterType.md) | The type of the parameter. |
| [AnimatorCullingMode](AnimatorCullingMode.md) | The culling mode for an Animator. |
| [AnimatorRecorderMode](AnimatorRecorderMode.md) | The mode of the Animator's recorder. |
| [AnimatorUpdateMode](AnimatorUpdateMode.md) | Controls when and how the Animator component updates animations. |
| [ArmDof](ArmDof.md) | Enumeration of all the muscles in an arm. |
| [AvatarIKGoal](AvatarIKGoal.md) | IK Goal. |
| [AvatarIKHint](AvatarIKHint.md) | IK Hint. |
| [AvatarMaskBodyPart](AvatarMaskBodyPart.md) | Avatar body part. |
| [AvatarTarget](AvatarTarget.md) | Target. |
| [Axis](Animations.Axis.md) | Represents the axes used in 3D space. |
| [BodyDof](BodyDof.md) | Enumeration of all the muscles in the body. |
| [CustomStreamPropertyType](Animations.CustomStreamPropertyType.md) | The type of custom stream property to create using BindCustomStreamProperty |
| [DurationUnit](DurationUnit.md) | Describe the unit of a duration. |
| [FingerDof](FingerDof.md) | Enumeration of all the muscles in a finger. |
| [HeadDof](HeadDof.md) | Enumeration of all the muscles in the head. |
| [HumanBodyBones](HumanBodyBones.md) | Human Body Bones. |
| [HumanPartDof](HumanPartDof.md) | Enumeration of all the parts in a human. |
| [LegDof](LegDof.md) | Enumeration of all the muscles in a leg. |
| [PlayMode](PlayMode.md) | Options that choose which animations to stop when playing an animation. |
| [QueueMode](QueueMode.md) | Used by Animation.Play function. |
