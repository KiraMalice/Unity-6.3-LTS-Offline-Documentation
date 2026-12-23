---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shaders.ShaderBuildSettings.KeywordOverrideInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shaders.ShaderBuildSettings.KeywordOverrideInfo.html"
source_sha256: 553c53f63b04b4888efda9d1a1d4db52e64e758f50b70d9d9b0149ac7f08c001
---

# KeywordOverrideInfo

struct in
UnityEditor.Shaders

## Declaration

```csharp

```

### Description

Data representing a single keyword in a keyword declaration override.

This struct identifies a shader keyword and determines if it should be kept in the build or stripped out.  
  
Additional resources: [ShaderBuildSettings](Shaders.ShaderBuildSettings.md), ShaderBuildSettings.KeywordDeclarationOverride.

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
| [keepInBuild](Shaders.ShaderBuildSettings.KeywordOverrideInfo-keepInBuild.md) | Determines if this keyword is kept in the build, or stripped as if it was never declared. |
| [name](Shaders.ShaderBuildSettings.KeywordOverrideInfo-name.md) | The name of the keyword this override is targeting. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ShaderBuildSettings.KeywordOverrideInfo](Shaders.ShaderBuildSettings.KeywordOverrideInfo-ctor.md) | Creates a new settings data element for specifying a keyword in a ShaderBuildSettings.KeywordDeclarationOverride. |

### Public Methods

| Method | Description |
| --- | --- |
| [IsValid](Shaders.ShaderBuildSettings.KeywordOverrideInfo.IsValid.md) | Validates the keyword name according to shader keyword syntax. |
