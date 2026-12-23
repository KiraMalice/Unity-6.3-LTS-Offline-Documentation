---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Android.Gradle.Manifest.Manifest.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Android.Gradle.Manifest.Manifest.html"
source_sha256: 92802ec41c6811ebc5789c7e9ce6489561b2481829207433acee20a7a51bc3fe
---

# Manifest

class in
Unity.Android.Gradle.Manifest

/

Inherits from:[Unity.Android.Gradle.Manifest.BaseElement](Unity.Android.Gradle.Manifest.BaseElement.md)

## Declaration

```csharp

```

### Description

The C# definition of the  `<manifest>`  Android Manifest element.

For more information about the element, see Android's documentation: [Manifest element](https://developer.android.com/guide/topics/manifest/manifest-element)

### Properties

| Property | Description |
| --- | --- |
| [Application](Unity.Android.Gradle.Manifest.Manifest.Application.md) | Child element <application>. |
| [Attributes](Unity.Android.Gradle.Manifest.Manifest.Attributes.md) | The attributes container for the <manifest> element. |
| [CompatibleScreens](Unity.Android.Gradle.Manifest.Manifest.CompatibleScreens.md) | Child element <compatible-screens>. |
| [InstrumentationList](Unity.Android.Gradle.Manifest.Manifest.InstrumentationList.md) | List of <instrumentation> child elements. |
| [PermissionGroupList](Unity.Android.Gradle.Manifest.Manifest.PermissionGroupList.md) | List of <permission-group> child elements. |
| [PermissionList](Unity.Android.Gradle.Manifest.Manifest.PermissionList.md) | List of <permission> child elements. |
| [PermissionTreeList](Unity.Android.Gradle.Manifest.Manifest.PermissionTreeList.md) | List of <permission-tree> child elements. |
| [QueriesList](Unity.Android.Gradle.Manifest.Manifest.QueriesList.md) | List of <queries> child elements. |
| [SupportsGlTextureList](Unity.Android.Gradle.Manifest.Manifest.SupportsGlTextureList.md) | List of <supports-gl-texture> child elements. |
| [SupportsScreens](Unity.Android.Gradle.Manifest.Manifest.SupportsScreens.md) | Child element <supports-screens>. |
| [UsesConfiguration](Unity.Android.Gradle.Manifest.Manifest.UsesConfiguration.md) | Child element <uses-configuration>. |
| [UsesFeatureList](Unity.Android.Gradle.Manifest.Manifest.UsesFeatureList.md) | List of <uses-feature> child elements. |
| [UsesPermissionList](Unity.Android.Gradle.Manifest.Manifest.UsesPermissionList.md) | List of <uses-permission> child elements. |
| [UsesPermissionSdk23List](Unity.Android.Gradle.Manifest.Manifest.UsesPermissionSdk23List.md) | List of <uses-permission-sdk-23> child elements. |
| [UsesSdk](Unity.Android.Gradle.Manifest.Manifest.UsesSdk.md) | Child element <uses-sdk>. |

### Constructors

| Constructor | Description |
| --- | --- |
| [Manifest](Unity.Android.Gradle.Manifest.Manifest-ctor.md) | Element constructor. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddUsesFeature](Unity.Android.Gradle.Manifest.Manifest.AddUsesFeature.md) | Adds <uses-feature> element as a child. |
| [AddUsesPermission](Unity.Android.Gradle.Manifest.Manifest.AddUsesPermission.md) | Adds <uses-permission> element as a child. |
| [GetActivitiesWithLauncherIntent](Unity.Android.Gradle.Manifest.Manifest.GetActivitiesWithLauncherIntent.md) | Gets the <activity> elements that contain the LAUNCHER category in an <intent-filter> element. |
| [GetActivityAliasesWithLauncherIntent](Unity.Android.Gradle.Manifest.Manifest.GetActivityAliasesWithLauncherIntent.md) | Gets the <activity-alias> elements from the manifest that contain the LAUNCHER category in an <intent-filter> element. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [CustomElements](Unity.Android.Gradle.Manifest.BaseElement.CustomElements.md) | Custom child elements. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddCustomElement](Unity.Android.Gradle.Manifest.BaseElement.AddCustomElement.md) | Adds a new element as a child. |
| [GetAllAttributes](Unity.Android.Gradle.Manifest.BaseElement.GetAllAttributes.md) | Gets all attributes on this element. |
| [GetCustomAttribute](Unity.Android.Gradle.Manifest.BaseElement.GetCustomAttribute.md) | Gets a custom attribute by attribute name. |
| [GetID](Unity.Android.Gradle.Manifest.BaseElement.GetID.md) | Gets the unique ID of the element. |
| [GetName](Unity.Android.Gradle.Manifest.BaseElement.GetName.md) | Gets the element name. |
| [GetUniqueName](Unity.Android.Gradle.Manifest.BaseElement.GetUniqueName.md) | Gets a unique name of the element. |
| [Remove](Unity.Android.Gradle.Manifest.BaseElement.Remove.md) | Removes this element from the file. |
| [RemoveCustomAttribute](Unity.Android.Gradle.Manifest.BaseElement.RemoveCustomAttribute.md) | Removes a custom attribute by name. |
| [ResolveConflict](Unity.Android.Gradle.Manifest.BaseElement.ResolveConflict.md) | Resolve a conflict if element was already modified by another script. |
| [SetCustomAttribute](Unity.Android.Gradle.Manifest.BaseElement.SetCustomAttribute.md) | Sets a custom attribute with name and value. |
