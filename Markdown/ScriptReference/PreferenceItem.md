---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PreferenceItem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PreferenceItem.html"
source_sha256: 9ff600fd078a65bfc7d5ca13bc5a5568ed56bdbf817495c8e0d5c69ddff95db5
---

**Method group is Obsolete**

# PreferenceItem

class in
UnityEditor

## Declaration

```csharp
Obsolete
```

### Description

(Obsolete: use the SettingsProvider class instead) The PreferenceItem attribute allows you to add preferences sections to the Preferences window.

The PreferenceItem attribute turns any static function into an OnGUI callback. Only static functions can use the PreferenceItem attribute. By default all current PreferenceItems are included in the Unified Settings window and you get a warning to use the SettingsProvider attribute instead.

```csharp
using UnityEngine;
using UnityEditor;


public class ExampleScript : MonoBehaviour
{
    // Have we loaded the prefs yet
    private static bool prefsLoaded = false;

    // The Preferences
    public static bool boolPreference = false;

    // Add preferences section named "My Preferences" to the Preferences window
    [PreferenceItem("My Preferences")]
    public static void PreferencesGUI()
    {
        // Load the preferences
        if (!prefsLoaded)
        {
            boolPreference = EditorPrefs.GetBool("BoolPreferenceKey", false);
            prefsLoaded = true;
        }

        // Preferences GUI
        boolPreference = EditorGUILayout.Toggle("Bool Preference", boolPreference);

        // Save the preferences
        if (GUI.changed)
            EditorPrefs.SetBool("BoolPreferenceKey", boolPreference);
    }
}
```
