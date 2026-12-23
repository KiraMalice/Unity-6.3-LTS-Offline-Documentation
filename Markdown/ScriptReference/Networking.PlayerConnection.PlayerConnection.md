---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.PlayerConnection.PlayerConnection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.PlayerConnection.PlayerConnection.html"
source_sha256: 8b9b5bcbe1c157e6fba5cf428858eb56117a860051940dc6e0befb8c01d7fc95
---

# PlayerConnection

class in
UnityEngine.Networking.PlayerConnection

/

Inherits from:[ScriptableObject](ScriptableObject.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

  

Implements interfaces:[IEditorPlayerConnection](Networking.PlayerConnection.IEditorPlayerConnection.md)

## Declaration

```csharp

```

### Description

Used for handling the network connection from the Player to the Editor.

Sets up events for connecting to and sending data to the Editor.  
  
This can only be used in a class that inherits from MonoBehaviour, Object or ScriptableObject.

### Static Properties

| Property | Description |
| --- | --- |
| [instance](Networking.PlayerConnection.PlayerConnection-instance.md) | Returns a singleton instance of a PlayerConnection. |

### Properties

| Property | Description |
| --- | --- |
| [isConnected](Networking.PlayerConnection.PlayerConnection-isConnected.md) | Returns true when the Editor is connected to the Player. |

### Public Methods

| Method | Description |
| --- | --- |
| [BlockUntilRecvMsg](Networking.PlayerConnection.PlayerConnection.BlockUntilRecvMsg.md) | Blocks the calling thread until either a message with the specified messageId is received or the specified time-out elapses. |
| [DisconnectAll](Networking.PlayerConnection.PlayerConnection.DisconnectAll.md) | This disconnects all of the active connections. |
| [Register](Networking.PlayerConnection.PlayerConnection.Register.md) | Registers a listener for a specific message ID, with an Action to be executed whenever that message is received by the Editor. This ID must be the same as for messages sent from EditorConnection.Send(). |
| [RegisterConnection](Networking.PlayerConnection.PlayerConnection.RegisterConnection.md) | Registers a callback that is invoked when the Editor connects to the Player. |
| [RegisterDisconnection](Networking.PlayerConnection.PlayerConnection.RegisterDisconnection.md) | Registers a callback to be called when Editor disconnects. |
| [Send](Networking.PlayerConnection.PlayerConnection.Send.md) | Sends data to the Editor. |
| [TrySend](Networking.PlayerConnection.PlayerConnection.TrySend.md) | Attempt to sends data to the Editor. |
| [Unregister](Networking.PlayerConnection.PlayerConnection.Unregister.md) | Deregisters a message listener. |
| [UnregisterConnection](Networking.PlayerConnection.PlayerConnection.UnregisterConnection.md) | Unregisters the connection callback. |
| [UnregisterDisconnection](Networking.PlayerConnection.PlayerConnection.UnregisterDisconnection.md) | Unregisters the disconnection callback. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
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
| [CreateInstance](ScriptableObject.CreateInstance.md) | Creates an instance of a scriptable object. |

### Operators

| Operator | Description |
| --- | --- |
| [bool](Object-operator_Object.md) | Determines whether the object exists. |
| [operator !=](Object-operator_ne.md) | Compares if two objects refer to a different object. |
| [operator ==](Object-operator_eq.md) | Compares two object references to see if they refer to the same object. |

### Messages

| Message | Description |
| --- | --- |
| [Awake](ScriptableObject.Awake.md) | Called when an instance of ScriptableObject is created. |
| [OnDestroy](ScriptableObject.OnDestroy.md) | This function is called when the scriptable object will be destroyed. |
| [OnDisable](ScriptableObject.OnDisable.md) | This function is called when the scriptable object goes out of scope. |
| [OnEnable](ScriptableObject.OnEnable.md) | This function is called when the object is loaded. |
| [OnValidate](ScriptableObject.OnValidate.md) | Editor-only function that Unity calls when the script is loaded or a value changes in the Inspector. |
| [Reset](ScriptableObject.Reset.md) | Reset to default values. |
