---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.PlayerConnection.EditorConnection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.PlayerConnection.EditorConnection.html"
source_sha256: fe087783a9134c2bddc77b38d2cd81ba29eb89939adc4d96a72bd6cce3e79b8b
---

# EditorConnection

class in
UnityEditor.Networking.PlayerConnection

/

Inherits from:[ScriptableSingleton\_1](ScriptableSingleton_1.md)

  

Implements interfaces:[IEditorPlayerConnection](Networking.PlayerConnection.IEditorPlayerConnection.md)

## Declaration

```csharp

```

### Description

Handles the connection from the Editor to the Player.

Sets up events for connecting to and sending data to the Player.  
  
This is a singleton class and can be accessed using EditorConnection.instance.  
  
This can only be used in a class that inherits from MonoBehaviour, Object or ScriptableObject.  
  
Set the "Autoconnect Profiler" in the Build Settings or build the Player through code with the BuildPipeline using build options: [BuildOptions.ConnectToHost](BuildOptions.ConnectToHost.md) and [BuildOptions.Development](BuildOptions.Development.md) to initialize the connection.  
  
The Player ID is used to tell multiple connected Players apart. By default, data is sent to all Players. A connected Player's ID is not guaranteed to be the same the next time it connects.

```csharp
using System;
using UnityEngine;
using UnityEditor;
using System.Text;
using UnityEditor.Networking.PlayerConnection;
using UnityEngine.Networking.PlayerConnection;

public class EditorConnectionExample : EditorWindow
{
    public static readonly Guid kMsgSendEditorToPlayer = new Guid("EXAMPLEGUID");
    public static readonly Guid kMsgSendPlayerToEditor = new Guid("EXAMPLEGUID");

    [MenuItem("Test/EditorConnectionExample")]
    static void Init()
    {
        EditorConnectionExample window = (EditorConnectionExample)EditorWindow.GetWindow(typeof(EditorConnectionExample));
        window.Show();
        window.titleContent = new GUIContent("EditorConnectionExample");
    }

    void OnEnable()
    {
        EditorConnection.instance.Initialize();
        EditorConnection.instance.Register(kMsgSendPlayerToEditor, OnMessageEvent);
    }

    void OnDisable()
    {
        EditorConnection.instance.Unregister(kMsgSendPlayerToEditor, OnMessageEvent);
        EditorConnection.instance.DisconnectAll();
    }

    private void OnMessageEvent(MessageEventArgs args)
    {
        var text = Encoding.ASCII.GetString(args.data);
        Debug.Log("Message from player: " + text);
    }

    void OnGUI()
    {
        var playerCount = EditorConnection.instance.ConnectedPlayers.Count;
        StringBuilder builder = new StringBuilder();
        builder.AppendLine(string.Format("{0} players connected.", playerCount));
        int i = 0;
        foreach (var p in EditorConnection.instance.ConnectedPlayers)
        {
            builder.AppendLine(string.Format("[{0}] - {1} {2}", i++, p.name, p.playerId));
        }
        EditorGUILayout.HelpBox(builder.ToString(), MessageType.Info);

        if (GUILayout.Button("Send message to player"))
        {
            EditorConnection.instance.Send(kMsgSendEditorToPlayer, Encoding.ASCII.GetBytes("Hello from Editor"));
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [ConnectedPlayers](Networking.PlayerConnection.EditorConnection.ConnectedPlayers.md) | A list of the connected Players. |

### Public Methods

| Method | Description |
| --- | --- |
| [DisconnectAll](Networking.PlayerConnection.EditorConnection.DisconnectAll.md) | Disconnects all of the active connections between the Editor and the Players. |
| [Initialize](Networking.PlayerConnection.EditorConnection.Initialize.md) | Initializes the EditorConnection. |
| [Register](Networking.PlayerConnection.EditorConnection.Register.md) | Registers a callback on a certain message ID. |
| [RegisterConnection](Networking.PlayerConnection.EditorConnection.RegisterConnection.md) | Registers a callback, executed when a new Player connects to the Editor. |
| [RegisterDisconnection](Networking.PlayerConnection.EditorConnection.RegisterDisconnection.md) | Registers a callback on a Player when that Player disconnects. |
| [Send](Networking.PlayerConnection.EditorConnection.Send.md) | Sends data to the connected Players. |
| [TrySend](Networking.PlayerConnection.EditorConnection.TrySend.md) | Attempts to send data from the Editor to the connected Players. |
| [Unregister](Networking.PlayerConnection.EditorConnection.Unregister.md) | Deregisters a registered callback. |
| [UnregisterConnection](Networking.PlayerConnection.EditorConnection.UnregisterConnection.md) | Unregisters the connection callback. |
| [UnregisterDisconnection](Networking.PlayerConnection.EditorConnection.UnregisterDisconnection.md) | Unregisters the disconnection callback. |

### Inherited Members

### Static Properties

| Property | Description |
| --- | --- |
| [instance](ScriptableSingleton_1-instance.md) | Gets the instance of the Singleton. Unity creates the Singleton instance when this property is accessed for the first time. If you use the FilePathAttribute, then Unity loads the data on the first access as well. |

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

### Protected Methods

| Method | Description |
| --- | --- |
| [Save](ScriptableSingleton_1.Save.md) | Saves the current state of the ScriptableSingleton. |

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
| [GetFilePath](ScriptableSingleton_1.GetFilePath.md) | Get the file path where this ScriptableSingleton is saved to. |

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
