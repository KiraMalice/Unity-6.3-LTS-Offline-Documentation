---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Android.Gradle.GradlePropertiesFile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Android.Gradle.GradlePropertiesFile.html"
source_sha256: ca1a8e4a774f675c507b1e20a02ccc3f5852627d0ae2bd41381203219a40f9ad
---

# GradlePropertiesFile

class in
Unity.Android.Gradle

/

Inherits from:[Unity.Android.Gradle.BaseGradleFile](Unity.Android.Gradle.BaseGradleFile.md)

## Declaration

```csharp

```

### Description

The C# definition of `gradle.properties` file.

For more information about the file, see Android's documentation: [Gradle properties files](https://developer.android.com/studio/build#properties-files)

### Properties

| Property | Description |
| --- | --- |
| [JvmArgs](Unity.Android.Gradle.GradlePropertiesFile.JvmArgs.md) | The C# definition of the org.gradle.jvmargs property. |
| [Parallel](Unity.Android.Gradle.GradlePropertiesFile.Parallel.md) | The C# definition of the org.gradle.parallel property. |
| [UnityProjectPath](Unity.Android.Gradle.GradlePropertiesFile.UnityProjectPath.md) | The C# definition of the unityProjectPath. Path to Unity project. |
| [UnityRootPath](Unity.Android.Gradle.GradlePropertiesFile.UnityRootPath.md) | The C# definition of the unityRootPath. Path to Unity executable. |
| [UnityStreamingAssets](Unity.Android.Gradle.GradlePropertiesFile.UnityStreamingAssets.md) | The C# definition of the unityStreamingAssets. List of files that are provided as streaming assets and won't be compressed. |

### Constructors

| Constructor | Description |
| --- | --- |
| [GradlePropertiesFile](Unity.Android.Gradle.GradlePropertiesFile-ctor.md) | File constructor. |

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
