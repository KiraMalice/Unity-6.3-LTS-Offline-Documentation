---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorPrefs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorPrefs.html"
source_sha256: 7bd1860a6c34f8321bfdfd49482eb76617d245abff977f4f6024a0f057e77bab
---

# EditorPrefs

class in
UnityEditor

## Declaration

```csharp

```

### Description

Stores and accesses Unity Editor preferences.

On macOS, EditorPrefs are stored in `~/Library/Preferences/com.unity3d.UnityEditor5.x.plist`.  
  
On Windows, EditorPrefs are stored in the registry under the
`HKCU\Software\Unity Technologies\Unity Editor 5.x` key.  
  
On Linux, EditorPrefs are stored in `~/.local/share/unity3d/prefs`.

### Static Methods

| Method | Description |
| --- | --- |
| [DeleteAll](EditorPrefs.DeleteAll.md) | Removes all keys and values from the preferences. Use with caution. |
| [DeleteKey](EditorPrefs.DeleteKey.md) | Removes key and its corresponding value from the preferences. |
| [GetBool](EditorPrefs.GetBool.md) | Returns the value corresponding to key in the preference file if it exists. |
| [GetFloat](EditorPrefs.GetFloat.md) | Returns the float value corresponding to key if it exists in the preference file. |
| [GetInt](EditorPrefs.GetInt.md) | Returns the value corresponding to key in the preference file if it exists. |
| [GetString](EditorPrefs.GetString.md) | Returns the value corresponding to key in the preference file if it exists. |
| [HasKey](EditorPrefs.HasKey.md) | Returns true if key exists in the preferences file. |
| [SetBool](EditorPrefs.SetBool.md) | Sets the value of the preference identified by key. |
| [SetFloat](EditorPrefs.SetFloat.md) | Sets the float value of the preference identified by key. |
| [SetInt](EditorPrefs.SetInt.md) | Sets the value of the preference identified by key as an integer. |
| [SetString](EditorPrefs.SetString.md) | Sets the value of the preference identified by key. Note that EditorPrefs does not support null strings and will store an empty string instead. |
