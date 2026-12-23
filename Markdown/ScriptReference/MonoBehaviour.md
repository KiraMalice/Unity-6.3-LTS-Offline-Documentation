---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.html"
source_sha256: ed45bc1784f55b33f2c0d34559fbee897c2d811fd8fbd042184c74de82e82684
---

# MonoBehaviour

class in
UnityEngine

/

Inherits from:[Behaviour](Behaviour.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Description

MonoBehaviour is a base class that many Unity scripts derive from.

MonoBehaviour offers life cycle functions that make it easier to develop with Unity.  
  
MonoBehaviours always exist as a [Component](Component.md) of a GameObject, and can be instantiated with [GameObject.AddComponent](GameObject.AddComponent.md).  
  
A MonoBehaviour can be deleted with [Object.Destroy](Object.Destroy.md) or [Object.DestroyImmediate](Object.DestroyImmediate.md). When the parent GameObject is destroyed all components are automatically deleted, including MonoBehaviours.  
  
After the underlying component is destroyed, the C# object for the MonoBehaviour remains in memory until garbage is collected. A MonoBehaviour in this state acts as if it is null. For example, it returns true for a "obj == null" check.
However, this class doesn't support the [null-conditional operator](https://docs.microsoft.com/en-us/dotnet/csharp/language-reference/language-specification/expressions#null-conditional-operator)  (**?.**) and the [null-coalescing operator](https://docs.microsoft.com/en-us/dotnet/csharp/language-reference/language-specification/expressions#the-null-coalescing-operator) (**??**).  
  
When a MonoBehaviour is serialized, the value of C# fields are included according to Unity's Serialization rules. See [Script Serialization](../Manual/script-serialization.md) for details.
The serialized data also includes internal properties, such as the reference to the [MonoScript](MonoScript.md) that tracks the implementation class for the object.  
  
For code samples, see the individual MonoBehaviour methods.  
  
**Note:** In the Editor, when the MonoBehaviour component is deactivated through the checkbox in the Inspector, it stops receiving calls to its [Event functions](../Manual/event-functions.md).  
  
Additional resources: The [Deactivating GameObjects](../Manual/DeactivatingGameObjects.md) page in the manual.

### Properties

| Property | Description |
| --- | --- |
| [destroyCancellationToken](MonoBehaviour-destroyCancellationToken.md) | Cancellation token raised when the MonoBehaviour is destroyed (Read Only). |
| [didAwake](MonoBehaviour-didAwake.md) | Returns a boolean value which represents if Awake was called. |
| [didStart](MonoBehaviour-didStart.md) | Returns a boolean value which represents if Start was called. |
| [runInEditMode](MonoBehaviour-runInEditMode.md) | Allow a specific instance of a MonoBehaviour to run in edit mode (only available in the editor). |
| [useGUILayout](MonoBehaviour-useGUILayout.md) | Disabling this lets you skip the GUI layout phase. |

### Public Methods

| Method | Description |
| --- | --- |
| [CancelInvoke](MonoBehaviour.CancelInvoke.md) | Cancels all Invoke calls on this MonoBehaviour. |
| [Invoke](MonoBehaviour.Invoke.md) | Invokes the method methodName in time seconds. |
| [InvokeRepeating](MonoBehaviour.InvokeRepeating.md) | Invokes the specified method after a specified delay, then repeatedly at the specified rate. |
| [IsInvoking](MonoBehaviour.IsInvoking.md) | Is any invoke on methodName pending? |
| [StartCoroutine](MonoBehaviour.StartCoroutine.md) | Starts a coroutine. |
| [StopAllCoroutines](MonoBehaviour.StopAllCoroutines.md) | Stops all coroutines running on this MonoBehaviour. |
| [StopCoroutine](MonoBehaviour.StopCoroutine.md) | Stops the first coroutine named methodName, or the coroutine stored in routine running on this behaviour. |

### Static Methods

| Method | Description |
| --- | --- |
| [print](MonoBehaviour-print.md) | Logs a message to the Unity Console. Functionally equivalent to Debug.Log. |

### Messages

| Message | Description |
| --- | --- |
| [Awake](MonoBehaviour.Awake.md) | Unity calls Awake when loading an instance of a script component. |
| [FixedUpdate](MonoBehaviour.FixedUpdate.md) | Update called at regular, fixed intervals as part of Unity's physics update loop. |
| [LateUpdate](MonoBehaviour.LateUpdate.md) | LateUpdate is called every frame, if the Behaviour is enabled. |
| [OnAnimatorIK](MonoBehaviour.OnAnimatorIK.md) | Callback for setting up animation IK (inverse kinematics). |
| [OnAnimatorMove](MonoBehaviour.OnAnimatorMove.md) | Callback for processing animation movements for modifying root motion. |
| [OnApplicationFocus](MonoBehaviour.OnApplicationFocus.md) | Sent to all GameObjects when the player gets or loses focus. |
| [OnApplicationPause](MonoBehaviour.OnApplicationPause.md) | Sent to all GameObjects when the playing application pauses or resumes on losing or regaining focus. |
| [OnApplicationQuit](MonoBehaviour.OnApplicationQuit.md) | Sent to all active GameObjects before the application quits. |
| [OnAudioFilterRead](MonoBehaviour.OnAudioFilterRead.md) | If OnAudioFilterRead is implemented, Unity will insert a custom filter into the audio DSP chain. |
| [OnBecameInvisible](MonoBehaviour.OnBecameInvisible.md) | Called when the renderer is no longer visible to any camera. |
| [OnBecameVisible](MonoBehaviour.OnBecameVisible.md) | Called when the renderer becomes visible to any camera. |
| [OnChildRectTransformDimensionsChange](MonoBehaviour.OnChildRectTransformDimensionsChange.md) | Called when a child RectTransform's dimensions change. |
| [OnCollisionEnter](MonoBehaviour.OnCollisionEnter.md) | OnCollisionEnter is called when this collider/rigidbody has begun touching another rigidbody/collider. |
| [OnCollisionEnter2D](MonoBehaviour.OnCollisionEnter2D.md) | Sent when an incoming collider makes contact with this object's collider (2D physics only). |
| [OnCollisionExit](MonoBehaviour.OnCollisionExit.md) | OnCollisionExit is called when this collider/rigidbody has stopped touching another rigidbody/collider. |
| [OnCollisionExit2D](MonoBehaviour.OnCollisionExit2D.md) | Sent when a collider on another object stops touching this object's collider (2D physics only). |
| [OnCollisionStay](MonoBehaviour.OnCollisionStay.md) | OnCollisionStay is called once per frame for every Collider or Rigidbody that touches another Collider or Rigidbody. |
| [OnCollisionStay2D](MonoBehaviour.OnCollisionStay2D.md) | Sent each frame where a collider on another object is touching this object's collider (2D physics only). |
| [OnControllerColliderHit](MonoBehaviour.OnControllerColliderHit.md) | OnControllerColliderHit is called when the CharacterController component hits a collider while performing a Move. |
| [OnDestroy](MonoBehaviour.OnDestroy.md) | Called when a GameObject or component is about to be destroyed. |
| [OnDisable](MonoBehaviour.OnDisable.md) | Called when a component itself is disabled or its parent GameObject is deactivated. |
| [OnDrawGizmos](MonoBehaviour.OnDrawGizmos.md) | Implement OnDrawGizmos if you want to draw gizmos that can be pickable and are always drawn. |
| [OnDrawGizmosSelected](MonoBehaviour.OnDrawGizmosSelected.md) | Implement OnDrawGizmosSelected to draw a gizmo if the object is selected. |
| [OnEnable](MonoBehaviour.OnEnable.md) | Called when a component of an active GameObject is first enabled. |
| [OnGUI](MonoBehaviour.OnGUI.md) | OnGUI is called for rendering and handling GUI events. |
| [OnJointBreak](MonoBehaviour.OnJointBreak.md) | Called when a joint attached to the same game object broke. |
| [OnJointBreak2D](MonoBehaviour.OnJointBreak2D.md) | Called when a Joint2D attached to the same game object breaks. |
| [OnMouseDown](MonoBehaviour.OnMouseDown.md) | OnMouseDown is called when the user presses the left mouse button while over the Collider. |
| [OnMouseDrag](MonoBehaviour.OnMouseDrag.md) | OnMouseDrag is called when the user has clicked on a Collider and is still holding down the mouse. |
| [OnMouseEnter](MonoBehaviour.OnMouseEnter.md) | Called when the mouse enters the Collider. |
| [OnMouseExit](MonoBehaviour.OnMouseExit.md) | Called when the mouse is not any longer over the Collider. |
| [OnMouseOver](MonoBehaviour.OnMouseOver.md) | Called every frame while the mouse is over the Collider. |
| [OnMouseUp](MonoBehaviour.OnMouseUp.md) | Called on releasing the mouse button while the mouse pointer is over the Collider attached to this GameObject. |
| [OnMouseUpAsButton](MonoBehaviour.OnMouseUpAsButton.md) | OnMouseUpAsButton is only called when the mouse is released over the same Collider as it was pressed. |
| [OnParticleCollision](MonoBehaviour.OnParticleCollision.md) | OnParticleCollision is called when a particle hits a Collider. |
| [OnParticleSystemStopped](MonoBehaviour.OnParticleSystemStopped.md) | OnParticleSystemStopped is called when all particles in the system have died, and no new particles will be born. New particles cease to be created either after Stop is called, or when the duration property of a non-looping system has been exceeded. |
| [OnParticleTrigger](MonoBehaviour.OnParticleTrigger.md) | OnParticleTrigger is called when any particles in a Particle System meet the conditions in the trigger module. |
| [OnParticleUpdateJobScheduled](MonoBehaviour.OnParticleUpdateJobScheduled.md) | OnParticleUpdateJobScheduled is called when a Particle System's built-in update job has been scheduled. |
| [OnPostRender](MonoBehaviour.OnPostRender.md) | Event function that Unity calls after a Camera renders the scene. |
| [OnPreCull](MonoBehaviour.OnPreCull.md) | Event function that Unity calls before a Camera culls the scene. |
| [OnPreRender](MonoBehaviour.OnPreRender.md) | Event function that Unity calls before a Camera renders the scene. |
| [OnRenderImage](MonoBehaviour.OnRenderImage.md) | Event function that Unity calls after a Camera has finished rendering, that allows you to modify the Camera's final image. |
| [OnRenderObject](MonoBehaviour.OnRenderObject.md) | OnRenderObject is called after camera has rendered the Scene. |
| [OnTransformChildrenChanged](MonoBehaviour.OnTransformChildrenChanged.md) | Called when the list of direct children of a GameObject's Transform changes. |
| [OnTransformParentChanged](MonoBehaviour.OnTransformParentChanged.md) | Called when a direct or indirect parent of a GameObject's Transform changes. |
| [OnTriggerEnter](MonoBehaviour.OnTriggerEnter.md) | Called when a collider enters a trigger collider. |
| [OnTriggerEnter2D](MonoBehaviour.OnTriggerEnter2D.md) | Sent when another object enters a trigger collider attached to this object (2D physics only). |
| [OnTriggerExit](MonoBehaviour.OnTriggerExit.md) | Called when a collider stops touching a trigger collider. |
| [OnTriggerExit2D](MonoBehaviour.OnTriggerExit2D.md) | Sent when another object leaves a trigger collider attached to this object (2D physics only). |
| [OnTriggerStay](MonoBehaviour.OnTriggerStay.md) | Called once per physics update for every collider that is touching the trigger. |
| [OnTriggerStay2D](MonoBehaviour.OnTriggerStay2D.md) | Sent once per physics update when another object is within a trigger collider attached to this object (2D physics only). |
| [OnValidate](MonoBehaviour.OnValidate.md) | Editor-only function that Unity calls when the script is loaded or a value changes in the Inspector. |
| [OnWillRenderObject](MonoBehaviour.OnWillRenderObject.md) | Called for each camera if the object is visible and not a UI element. |
| [Reset](MonoBehaviour.Reset.md) | Reset a component to default values. |
| [Start](MonoBehaviour.Start.md) | Start is called on the frame when a script is enabled just before any of the Update methods are called the first time. |
| [Update](MonoBehaviour.Update.md) | Update is called every frame, if the MonoBehaviour is enabled. |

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
