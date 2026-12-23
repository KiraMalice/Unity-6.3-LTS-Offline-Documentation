---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Android.Gradle.AssignType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Android.Gradle.AssignType.html"
source_sha256: 4b01a5c5a630aebcc6149659c93046a61787b5fce23d3dfe5606a0395626c006
---

# AssignType

enumeration

## Declaration

```csharp

```

### Description

An assign type for property elements.

Properties in gradle files use different ways to assign a value. Use the `AssignType` parameter to choose which way to assign the property value.

```csharp
using Unity.Android.Gradle;
using UnityEditor.Android;

public class ModifyProject : AndroidProjectFilesModifier
{
    public override void OnModifyAndroidProjectFiles(AndroidProjectFiles projectFiles)
    {
        // This will produce "buildToolsVersion = '30.0.0'"
        projectFiles.UnityLibraryBuildGradle.Android.BuildToolsVersion.Set("30.0.0", AssignType.Equals);
        // This will produce "compileSdk(30)"
        projectFiles.UnityLibraryBuildGradle.Android.CompileSdk.Set(30, AssignType.Parentheses);
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [None](Unity.Android.Gradle.AssignType.None.md) | Places value after a space: property value. |
| [Equals](Unity.Android.Gradle.AssignType.Equals.md) | Places value after an equals: property = value. |
| [PlusEquals](Unity.Android.Gradle.AssignType.PlusEquals.md) | Places value after plus-equals: property += value. |
| [Column](Unity.Android.Gradle.AssignType.Column.md) | Places value after a column: property : value. |
| [Parentheses](Unity.Android.Gradle.AssignType.Parentheses.md) | Places value in parentheses: property(value). |
| [Brackets](Unity.Android.Gradle.AssignType.Brackets.md) | Places value in brackets: property [value]. |
| [EqualsBrackets](Unity.Android.Gradle.AssignType.EqualsBrackets.md) | Places value in brackets after an equals: property = [value]. |
| [SetFunction](Unity.Android.Gradle.AssignType.SetFunction.md) | Places value in a set function: property.set(value). |
