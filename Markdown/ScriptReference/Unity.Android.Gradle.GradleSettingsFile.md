---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Android.Gradle.GradleSettingsFile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Android.Gradle.GradleSettingsFile.html"
source_sha256: d95dc32ddf7a6a927ab4bfdc089cb370a752eef50ce5e95bfe539e3571e89a08
---

# GradleSettingsFile

class in
Unity.Android.Gradle

/

Inherits from:[Unity.Android.Gradle.BaseGradleFile](Unity.Android.Gradle.BaseGradleFile.md)

## Declaration

```csharp

```

### Description

The C# definition of `settings.gradle` file.

For more information about the file, see Android's documentation: [The Gradle settings file](https://developer.android.com/studio/build#settings-file)

### Properties

| Property | Description |
| --- | --- |
| [DependencyResolutionManagement](Unity.Android.Gradle.GradleSettingsFile.DependencyResolutionManagement.md) | The C# definition of the dependencyResolutionManagement element in a gradle file. |
| [IncludeList](Unity.Android.Gradle.GradleSettingsFile.IncludeList.md) | The C# definition of a list of include element in a gradle file. |
| [PluginManagement](Unity.Android.Gradle.GradleSettingsFile.PluginManagement.md) | The C# definition of the pluginManagement element in a settings.gradle file. |

### Constructors

| Constructor | Description |
| --- | --- |
| [GradleSettingsFile](Unity.Android.Gradle.GradleSettingsFile-ctor.md) | Element constructor. |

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
