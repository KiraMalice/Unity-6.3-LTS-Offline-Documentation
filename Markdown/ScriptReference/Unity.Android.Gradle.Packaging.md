---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Android.Gradle.Packaging.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Android.Gradle.Packaging.html"
source_sha256: b735d090184cef85476a5ad030b39bc0273349e307b1b5c69d8e0cfbd74b6db1
---

# Packaging

class in
Unity.Android.Gradle

/

Inherits from:[Unity.Android.Gradle.BaseBlock](Unity.Android.Gradle.BaseBlock.md)

## Declaration

```csharp

```

### Description

The C# definition of the `packaging` element in a gradle file.

For more information about the file, see Android's documentation: [Packaging](https://developer.android.com/reference/tools/gradle-api/com/android/build/api/dsl/Packaging)

### Properties

| Property | Description |
| --- | --- |
| [JniLibs](Unity.Android.Gradle.Packaging.JniLibs.md) | Packaging options for native library (.so) files. |

### Constructors

| Constructor | Description |
| --- | --- |
| [Packaging](Unity.Android.Gradle.Packaging-ctor.md) | Element constructor. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddDoNotStrip](Unity.Android.Gradle.Packaging.AddDoNotStrip.md) | Adds a "doNotStrip {value}" property. |
| [AddExclude](Unity.Android.Gradle.Packaging.AddExclude.md) | Adds an "exclude {value}" property. |
| [AddMerge](Unity.Android.Gradle.Packaging.AddMerge.md) | Adds a "merge {value}" property. |
| [AddPickFirst](Unity.Android.Gradle.Packaging.AddPickFirst.md) | Adds a "pickFirst {value}" property. |
| [GetDoNotStripList](Unity.Android.Gradle.Packaging.GetDoNotStripList.md) | Gets all "doNotStrip" properties. |
| [GetDoNotStripProperty](Unity.Android.Gradle.Packaging.GetDoNotStripProperty.md) | Gets a "doNotStrip" property by value. |
| [GetExcludeList](Unity.Android.Gradle.Packaging.GetExcludeList.md) | Gets all "exclude" properties. |
| [GetExcludeProperty](Unity.Android.Gradle.Packaging.GetExcludeProperty.md) | Gets an "exclude" property by value. |
| [GetMergeList](Unity.Android.Gradle.Packaging.GetMergeList.md) | Gets all "merge" properties. |
| [GetMergeProperty](Unity.Android.Gradle.Packaging.GetMergeProperty.md) | Gets a "merge" property by value. |
| [GetPickFirstList](Unity.Android.Gradle.Packaging.GetPickFirstList.md) | Gets all "pickFirst" properties. |
| [GetPickFirstProperty](Unity.Android.Gradle.Packaging.GetPickFirstProperty.md) | Gets a "pickFirst" property by value. |
| [RemoveDoNotStrip](Unity.Android.Gradle.Packaging.RemoveDoNotStrip.md) | Removes all "doNotStrip" properties with given value. |
| [RemoveExclude](Unity.Android.Gradle.Packaging.RemoveExclude.md) | Removes all "exclude" properties with given value. |
| [RemoveMerge](Unity.Android.Gradle.Packaging.RemoveMerge.md) | Removes all "merge" properties with given value. |
| [RemovePickFirst](Unity.Android.Gradle.Packaging.RemovePickFirst.md) | Removes all "pickFirst" properties with given value. |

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
