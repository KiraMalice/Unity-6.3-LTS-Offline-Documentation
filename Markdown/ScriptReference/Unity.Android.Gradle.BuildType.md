---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Android.Gradle.BuildType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Android.Gradle.BuildType.html"
source_sha256: 38bd7645d952ee63c510413fa28ad3a2293e75953443efcdc7f8e29888776514
---

# BuildType

class in
Unity.Android.Gradle

/

Inherits from:[Unity.Android.Gradle.BaseBlock](Unity.Android.Gradle.BaseBlock.md)

## Declaration

```csharp

```

### Description

The C# definition of the `buildTypes` child element in a gradle file.

Build types define certain properties that Gradle uses when building and packaging your app, and are typically configured for different stages of your development lifecycle. For more information about the element, see Android's documentation: [buildType](https://developer.android.com/reference/tools/gradle-api/com/android/build/api/dsl/BuildType)

### Properties

| Property | Description |
| --- | --- |
| [Debuggable](Unity.Android.Gradle.BuildType.Debuggable.md) | The C# definition of the debuggable property. |
| [JniDebuggable](Unity.Android.Gradle.BuildType.JniDebuggable.md) | The C# definition of the jniDebuggable property. |
| [MinifyEnabled](Unity.Android.Gradle.BuildType.MinifyEnabled.md) | The C# definition of the minifyEnabled property. |
| [ProguardFiles](Unity.Android.Gradle.BuildType.ProguardFiles.md) | The C# definition of the proguardFiles property. |
| [SigningConfig](Unity.Android.Gradle.BuildType.SigningConfig.md) | The C# definition of the signingConfigs child elements in a gradle file. |

### Constructors

| Constructor | Description |
| --- | --- |
| [BuildType](Unity.Android.Gradle.BuildType-ctor.md) | Element constructor. |

### Inherited Members

### Public Methods

| Method | Description |
| --- | --- |
| [AddElement](Unity.Android.Gradle.BaseBlock.AddElement.md) | Adds a new element as a child. |
| [Clear](Unity.Android.Gradle.BaseBlock.Clear.md) | Clears the content of this element. |
| [GetElement](Unity.Android.Gradle.BaseBlock.GetElement.md) | Gets an element by ID. |
| [GetElements](Unity.Android.Gradle.BaseBlock.GetElements.md) | Gets all custom child elements. |
| [GetName](Unity.Android.Gradle.BaseBlock.GetName.md) | Gets the name of the block. In some cases, the name is the signature of the function. |
| [GetRaw](Unity.Android.Gradle.BaseBlock.GetRaw.md) | Gets the raw value of this block. |
| [GetUniqueName](Unity.Android.Gradle.BaseBlock.GetUniqueName.md) | Gets the unique name of the element. |
| [RemoveElement](Unity.Android.Gradle.BaseBlock.RemoveElement.md) | Removes a child element by id. |
| [SetRaw](Unity.Android.Gradle.BaseBlock.SetRaw.md) | Sets a raw string value to this block. |
| [ToString](Unity.Android.Gradle.BaseBlock.ToString.md) | Gets a serialized value from this block. |
| [AddElementDependencies](Unity.Android.Gradle.BaseElement.AddElementDependencies.md) | Adds a list of dependencies by ID to this element. |
| [AddElementDependency](Unity.Android.Gradle.BaseElement.AddElementDependency.md) | Adds a dependency to this element. |
| [GetElementDependenciesIDs](Unity.Android.Gradle.BaseElement.GetElementDependenciesIDs.md) | Gets a read-only list of element IDs that this element depends on. |
| [GetID](Unity.Android.Gradle.BaseElement.GetID.md) | Gets the unique ID of this element. |
| [Remove](Unity.Android.Gradle.BaseElement.Remove.md) | Removes this element from the file. |
| [RemoveAllElementDependencies](Unity.Android.Gradle.BaseElement.RemoveAllElementDependencies.md) | Remove all element dependencies. |
| [RemoveElementDependency](Unity.Android.Gradle.BaseElement.RemoveElementDependency.md) | Remove an element dependency. |
| [RemoveElementDependencyById](Unity.Android.Gradle.BaseElement.RemoveElementDependencyById.md) | Remove an element dependency by ID. |
| [ResolveConflict](Unity.Android.Gradle.BaseElement.ResolveConflict.md) | Resolve a conflict if another script has already modified the element. |
