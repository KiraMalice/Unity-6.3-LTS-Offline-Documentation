---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Android.Gradle.Android.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Android.Gradle.Android.html"
source_sha256: 352b285066c47dfe7480095951a7b64ee6a12e858c611de7dc45905f3b985b9a
---

# Android

class in
Unity.Android.Gradle

/

Inherits from:[Unity.Android.Gradle.BaseBlock](Unity.Android.Gradle.BaseBlock.md)

## Declaration

```csharp

```

### Description

The C# definition of the `android` element in a gradle file.

The main block that contains all Android-specific build options. For more information about the element, see Android's documentation: [Android Gradle plugin API](https://developer.android.com/reference/tools/gradle-api/com/android/build/api/dsl/package-summary)

### Properties

| Property | Description |
| --- | --- |
| [AfterEvaluate](Unity.Android.Gradle.Android.AfterEvaluate.md) | The C# definition of the AfterEvaluate element in a gradle file. |
| [AndroidComponents](Unity.Android.Gradle.Android.AndroidComponents.md) | The C# definition of the androidComponents element in a gradle file. |
| [AndroidResources](Unity.Android.Gradle.Android.AndroidResources.md) | The C# definition of the androidResources element in a gradle file. |
| [AssetPacks](Unity.Android.Gradle.Android.AssetPacks.md) | The C# definition of the assetPacks property. |
| [BuildToolsVersion](Unity.Android.Gradle.Android.BuildToolsVersion.md) | The C# definition of the buildToolsVersion property. |
| [BuildTypes](Unity.Android.Gradle.Android.BuildTypes.md) | The C# definition of the buildTypes element in a gradle file. |
| [CompileOptions](Unity.Android.Gradle.Android.CompileOptions.md) | The C# definition of the compileOptions element in a gradle file. |
| [CompileSdk](Unity.Android.Gradle.Android.CompileSdk.md) | Deprecated, use CompileSdkVersion instead. |
| [DefaultConfig](Unity.Android.Gradle.Android.DefaultConfig.md) | The C# definition of the defaultConfig property. |
| [ExternalNativeBuild](Unity.Android.Gradle.Android.ExternalNativeBuild.md) | The C# definition of the externalNativeBuild element in a gradle file. |
| [FlavorDimensions](Unity.Android.Gradle.Android.FlavorDimensions.md) | The C# definition of the flavorDimensions property. |
| [Lint](Unity.Android.Gradle.Android.Lint.md) | The C# definition of the lint element in a gradle file. |
| [Namespace](Unity.Android.Gradle.Android.Namespace.md) | The C# definition of the namespace property. |
| [NdkPath](Unity.Android.Gradle.Android.NdkPath.md) | The C# definition of the ndkPath property. |
| [Packaging](Unity.Android.Gradle.Android.Packaging.md) | The C# definition of the packaging element in a gradle file. |
| [ProductFlavors](Unity.Android.Gradle.Android.ProductFlavors.md) | The C# definition of acustom productFlavor element in a gradle file. |
| [SigningConfigs](Unity.Android.Gradle.Android.SigningConfigs.md) | The C# definition of the signingConfigs element in a gradle file. This element is a block and contains signingConfig elements. |
| [SourceSets](Unity.Android.Gradle.Android.SourceSets.md) | The C# definition of the sourceSets property. |

### Constructors

| Constructor | Description |
| --- | --- |
| [Android](Unity.Android.Gradle.Android-ctor.md) | Element constructor. |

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
