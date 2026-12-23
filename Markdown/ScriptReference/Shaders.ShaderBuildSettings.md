---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shaders.ShaderBuildSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shaders.ShaderBuildSettings.html"
source_sha256: bd621f25feaed5caf33ebf20740a9d856e8d1ff4f3484f9d32a931a7b03b8b3a
---

# ShaderBuildSettings

struct in
UnityEditor.Shaders

## Declaration

```csharp

```

### Description

Settings configuration data for how the shaders are handled during the build process.

Use `ShaderBuildSettings` to optimize shader variants for a project or build target.
A `ShaderBuildSettings` struct contains `KeywordDeclarationOverride` structs that either enable or disable shader keywords, strip keywords from the build entirely, or set whether Unity uses static or dynamic branching for keyword sets.   
  
This settings data is applied either to [EditorGraphicsSettings.SetShaderBuildSettings](Rendering.EditorGraphicsSettings.SetShaderBuildSettings.md) or the build profile data.   
  
To configure keyword overrides in the Editor, go to either the **Graphics** settings window or the **Build Profiles** window.  
  
Additional resources: [EditorGraphicsSettings.SetShaderBuildSettings](Rendering.EditorGraphicsSettings.SetShaderBuildSettings.md). [EditorGraphicsSettings.GetShaderBuildSettings](Rendering.EditorGraphicsSettings.GetShaderBuildSettings.md).

```csharp
using System;
using System.Collections.Generic;
using UnityEditor.Rendering;
using UnityEditor.Shaders;
using UnityEngine;

using KeywordDeclarationOverride = UnityEditor.Shaders.ShaderBuildSettings.KeywordDeclarationOverride;
using KeywordOverrideInfo = UnityEditor.Shaders.ShaderBuildSettings.KeywordOverrideInfo;

public class ShaderBuildSettingsExample
{
    void AddKeywordDeclarationOverride()
    {
        // Get current shader build settings either from the currently active build profile
        // or if none is active, the global graphics settings.
        ShaderBuildSettings buildSettings = EditorGraphicsSettings.GetShaderBuildSettings();

        // Create a new keyword declaration override
        var newOverride = new KeywordDeclarationOverride
        {
            // Define the set of keywords to override
            keywords = new KeywordOverrideInfo[] { new("_", true), new("LINEAR_BEAUTY", true), new("EXPONENTIAL_BEAUTY", true) },

            // Use dynamic branching. Note: The shader import fails if the shader code isn't compatible with dynamic branching.
            variantGenerationMode = ShaderBuildSettings.ShaderVariantGenerationMode.SingleVariantWithDynamicBranching
        };

        // Check if each keyword is valid
        foreach (var kw in newOverride.keywords)
        {
            Debug.Log(kw.name + (kw.keepInBuild ? ": keep" : ": strip"));
            if (!kw.IsValid())
                return;
        }

        // Check if an override is valid.
        string validationErrors;
        if (!newOverride.IsValid(out validationErrors))
        {
            Debug.LogError(validationErrors);
            return;
        }

        // Get the copy of the existing overrides, and add the new overrides struct
        var kwDeclarationOverrides = new List<KeywordDeclarationOverride>(buildSettings.GetKeywordDeclarationOverridesCopy());
        kwDeclarationOverrides.Add(newOverride);

        // Set the modified keyword declaration overrides on the settings data struct. Throw an exception if the data is invalid.
        try
        {
            buildSettings.KeywordDeclarationOverrides = kwDeclarationOverrides.ToArray();
        }
        catch (ArgumentException ex)
        {
            Debug.LogError(ex.Message);
            return;
        }

        // Apply the modified settings data back to the Graphics settings or Build Profile settings
        EditorGraphicsSettings.SetShaderBuildSettings(buildSettings);
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [KeywordDeclarationOverrides](Shaders.ShaderBuildSettings.KeywordDeclarationOverrides.md) | An array of all the keyword declaration overrides in this settings configuration. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetKeywordDeclarationOverridesCopy](Shaders.ShaderBuildSettings.GetKeywordDeclarationOverridesCopy.md) | Gets a copy of the keyword declaration overrides. |

### Static Methods

| Method | Description |
| --- | --- |
| [ValidateKeywordDeclarationOverrides](Shaders.ShaderBuildSettings.ValidateKeywordDeclarationOverrides.md) | Validates the keyword declaration override data. |
