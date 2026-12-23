---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Profile.BuildAutomationSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Profile.BuildAutomationSettings.html"
source_sha256: e6947cceacf4dcc6d7f73d596dc5f339b117a9425b3fbeb872658baabe822434
---

# BuildAutomationSettings

class in
UnityEditor.Build.Profile

/

Inherits from:[ScriptableObject](ScriptableObject.md)

## Declaration

```csharp

```

### Description

Provides a set of configuration options you can use to customize the settings used when starting a Cloud Build.

### Properties

| Property | Description |
| --- | --- |
| [androidSdkVersion](Build.Profile.BuildAutomationSettings-androidSdkVersion.md) | The specific version of the Android SDK to build your project with. |
| [buildTarget](Build.Profile.BuildAutomationSettings-buildTarget.md) | The BuildTarget of the Build Profile to be built in the cloud. |
| [credentialsId](Build.Profile.BuildAutomationSettings-credentialsId.md) | The Id of the Build Automation credentials to use to sign your cloud build. |
| [machineTypeId](Build.Profile.BuildAutomationSettings-machineTypeId.md) | The specs of the machine used to build your project in the Cloud. |
| [operatingSystemFamily](Build.Profile.BuildAutomationSettings-operatingSystemFamily.md) | The family of Operating System Build Automation will use to build your project on. |
| [operatingSystemValue](Build.Profile.BuildAutomationSettings-operatingSystemValue.md) | The specific version of the Operating System to use when building your project in the cloud. |
| [unityArchitecture](Build.Profile.BuildAutomationSettings-unityArchitecture.md) | Whether to use Silicon or Intel version of the Unity Editor. |
| [xcodeVersion](Build.Profile.BuildAutomationSettings-xcodeVersion.md) | The version of Xcode to use when building your project in the cloud. |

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
