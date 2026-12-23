---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Android.Gradle.GradlePlugin.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Android.Gradle.GradlePlugin.html"
source_sha256: 072c050d12c2b4569f037fe04d74588476834cd272ae6b5e071495696d64662d
---

# GradlePlugin

class in
Unity.Android.Gradle

/

Inherits from:[Unity.Android.Gradle.Element](Unity.Android.Gradle.Element.md)

## Declaration

```csharp

```

### Description

Definition of a dependency gradle plugin.

For more information about the element, see Gradle's documentation: [Applying plugins with the plugins DSL](https://docs.gradle.org/current/userguide/plugins.html#sec:plugins_block)

### Properties

| Property | Description |
| --- | --- |
| [Apply](Unity.Android.Gradle.GradlePlugin.Apply.md) | The C# definition of the apply property. |
| [Id](Unity.Android.Gradle.GradlePlugin.Id.md) | Id of the plugin. |
| [Version](Unity.Android.Gradle.GradlePlugin.Version.md) | The C# definition of the version property. |

### Constructors

| Constructor | Description |
| --- | --- |
| [GradlePlugin](Unity.Android.Gradle.GradlePlugin-ctor.md) | Element constructor. |

### Public Methods

| Method | Description |
| --- | --- |
| [ToString](Unity.Android.Gradle.GradlePlugin.ToString.md) | Gets a serialized value of this element. |

### Inherited Members

### Public Methods

| Method | Description |
| --- | --- |
| [AddElementDependencies](Unity.Android.Gradle.BaseElement.AddElementDependencies.md) | Adds a list of dependencies by ID to this element. |
| [AddElementDependency](Unity.Android.Gradle.BaseElement.AddElementDependency.md) | Adds a dependency to this element. |
| [Clear](Unity.Android.Gradle.BaseElement.Clear.md) | Clears the content of this element. |
| [GetElementDependenciesIDs](Unity.Android.Gradle.BaseElement.GetElementDependenciesIDs.md) | Gets a read-only list of element IDs that this element depends on. |
| [GetID](Unity.Android.Gradle.BaseElement.GetID.md) | Gets the unique ID of this element. |
| [GetRaw](Unity.Android.Gradle.BaseElement.GetRaw.md) | Gets the raw value of this element. |
| [Remove](Unity.Android.Gradle.BaseElement.Remove.md) | Removes this element from the file. |
| [RemoveAllElementDependencies](Unity.Android.Gradle.BaseElement.RemoveAllElementDependencies.md) | Remove all element dependencies. |
| [RemoveElementDependency](Unity.Android.Gradle.BaseElement.RemoveElementDependency.md) | Remove an element dependency. |
| [RemoveElementDependencyById](Unity.Android.Gradle.BaseElement.RemoveElementDependencyById.md) | Remove an element dependency by ID. |
| [ResolveConflict](Unity.Android.Gradle.BaseElement.ResolveConflict.md) | Resolve a conflict if another script has already modified the element. |
| [SetRaw](Unity.Android.Gradle.BaseElement.SetRaw.md) | Sets a raw string value to this element. |
| [GetUniqueName](Unity.Android.Gradle.Element.GetUniqueName.md) | Gets the unique name of the element. Element type combined with element ID will be returned. |
