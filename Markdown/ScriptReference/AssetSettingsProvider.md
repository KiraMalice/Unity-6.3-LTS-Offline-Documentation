---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetSettingsProvider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetSettingsProvider.html"
source_sha256: e8b99c02bd1f91abbc31ec2335711de41e9504ccee6017aceb412fdc81c942dd
---

# AssetSettingsProvider

class in
UnityEditor

/

Inherits from:[SettingsProvider](SettingsProvider.md)

## Declaration

```csharp

```

### Description

AssetSettingsProvider is a specialization of the [SettingsProvider](SettingsProvider.md) class that converts legacy settings to Unified Settings. Legacy settings include any settings that used the Inspector to modify themselves, such as the \*.asset files under the ProjectSettings folder. Under the hood, AssetSettingsProvider creates an [Editor](Editor.md) for specific Assets and builds the UI for the Settings window by wrapping the [Editor.OnInspectorGUI](Editor.OnInspectorGUI.md) function.  
  
Internally we use this class to wrap our existing settings.

```csharp
using UnityEditor;
using UnityEngine;

// Create a new type of Settings Asset.
class MyCustomSettings : ScriptableObject
{
    public const string k_MyCustomSettingsPath = "Assets/Editor/MyCustomSettings.asset";

    [SerializeField]
    private int m_Number;

    [SerializeField]
    private string m_SomeString;

    internal static SerializedObject GetSettings()
    {
        var settings = AssetDatabase.LoadAssetAtPath<MyCustomSettings>(k_MyCustomSettingsPath);
        if (settings == null)
        {
            settings = ScriptableObject.CreateInstance<MyCustomSettings>();
            settings.m_Number = 42;
            settings.m_SomeString = "The answer to the universe";
            AssetDatabase.CreateAsset(settings, k_MyCustomSettingsPath);
        }

        return new SerializedObject(settings);
    }
}

[CustomEditor(typeof(MyCustomSettings))]
class MyCustomSettingsEditor : Editor
{
    // Nothing to do, this uses the Generic Editor to display MyCustomSettings properties
}

class AssetSettingsProviderRegister
{
    [SettingsProvider]
    public static SettingsProvider CreateFromFilePath()
    {
        // Create an AssetSettingsProvider from a file path:
        var provider = AssetSettingsProvider.CreateProviderFromAssetPath("Project/AssetSettings/FromFile", MyCustomSettings.k_MyCustomSettingsPath);

        // Register keywords from the properties of MyCustomSettings
        provider.keywords = SettingsProvider.GetSearchKeywordsFromSerializedObject(new SerializedObject(AssetDatabase.LoadAllAssetsAtPath(MyCustomSettings.k_MyCustomSettingsPath)));
        return provider;
    }

    [SettingsProvider]
    public static SettingsProvider CreateFromSettingsObject()
    {
        // Create an AssetSettingsProvider from a settings object (UnityEngine.Object):
        var settingsObj = AssetDatabase.LoadAssetAtPath<UnityEngine.Object>(MyCustomSettings.k_MyCustomSettingsPath);
        var provider = AssetSettingsProvider.CreateProviderFromObject("Project/AssetSettings/FromObject", settingsObj);

        // Register keywords from the properties of MyCustomSettings
        provider.keywords = SettingsProvider.GetSearchKeywordsFromSerializedObject(new SerializedObject(settingsObj));
        return provider;
    }

    [SettingsProvider]
    public static SettingsProvider CreateFromSettingsFromFunctor()
    {
        // Create an AssetSettingsProvider from a functor that must return a UnityEngine.Object:
        var provider = new AssetSettingsProvider("Project/AssetSettings/FromFunctor", () => Editor.CreateEditor(AssetDatabase.LoadAssetAtPath<UnityEngine.Object>(MyCustomSettings.k_MyCustomSettingsPath)));

        // Register keywords from the properties of MyCustomSettings
        provider.keywords = SettingsProvider.GetSearchKeywordsFromSerializedObject(new SerializedObject(AssetDatabase.LoadAllAssetsAtPath(MyCustomSettings.k_MyCustomSettingsPath)));
        return provider;
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [settingsEditor](AssetSettingsProvider-settingsEditor.md) | Editor providing UI to modify the settings. |

### Constructors

| Constructor | Description |
| --- | --- |
| [AssetSettingsProvider](AssetSettingsProvider-ctor.md) | Creates a new AssetSettingsProvider so you can wrap legacy settings (that is, settings that previously appeared in the Inspector). |

### Public Methods

| Method | Description |
| --- | --- |
| [OnActivate](AssetSettingsProvider.OnActivate.md) | Overrides SettingsProvider.OnActivate for this AssetSettingsProvider. |
| [OnDeactivate](AssetSettingsProvider.OnDeactivate.md) | Overrides SettingsProvider.OnDeactivate for this AssetSettingsProvider. |
| [OnFooterBarGUI](AssetSettingsProvider.OnFooterBarGUI.md) | Overrides SettingsProvider.OnFooterBarGUI for this AssetSettingsProvider. |
| [OnGUI](AssetSettingsProvider.OnGUI.md) | Overrides SettingsProvider.OnGUI for this AssetSettingsProvider. |
| [OnTitleBarGUI](AssetSettingsProvider.OnTitleBarGUI.md) | Overrides SettingsProvider.OnTitleBarGUI for this AssetSettingsProvider. This draws the button bar that contains the "add to preset" and the "help" buttons. |

### Static Methods

| Method | Description |
| --- | --- |
| [CreateProviderFromAssetPath](AssetSettingsProvider.CreateProviderFromAssetPath.md) | Create an AssetSettingsProvider from an asset path. |
| [CreateProviderFromObject](AssetSettingsProvider.CreateProviderFromObject.md) | Create an AssetSettingsProvider from a settings object. |
| [CreateProviderFromResourcePath](AssetSettingsProvider.CreateProviderFromResourcePath.md) | Create an AssetSettingsProvider from an asset resource path. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [activateHandler](SettingsProvider-activateHandler.md) | Overrides SettingsProvider.OnActivate. |
| [deactivateHandler](SettingsProvider-deactivateHandler.md) | Overrides SettingsProvider.OnDeactivate. |
| [footerBarGuiHandler](SettingsProvider-footerBarGuiHandler.md) | Overrides SettingsProvider.OnFooterBarGUI. |
| [guiHandler](SettingsProvider-guiHandler.md) | Overrides SettingsProvider.OnGUI. |
| [hasSearchInterestHandler](SettingsProvider-hasSearchInterestHandler.md) | Overrides SettingsProvider.HasSearchInterest. |
| [inspectorUpdateHandler](SettingsProvider-inspectorUpdateHandler.md) | Overrides SettingsProvider.OnInspectorUpdate. |
| [keywords](SettingsProvider-keywords.md) | Gets or sets the list of keywords to compare against what the user is searching for. When the user enters values in the search box on the Settings window, SettingsProvider.HasSearchInterest tries to match those keywords to this list. |
| [label](SettingsProvider-label.md) | Gets or sets the display name of the SettingsProvider as it appears in the Settings window. If not set, the Settings window uses last token of SettingsProvider.settingsPath instead. |
| [scope](SettingsProvider-scope.md) | Gets the Scope of the SettingsProvider. The Scope determines whether the SettingsProvider appears in the Preferences window (SettingsScope.User) or the Settings window (SettingsScope.Project). |
| [settingsPath](SettingsProvider-settingsPath.md) | Gets Path used to place the SettingsProvider in the tree view of the Settings window. The path should be unique among all other settings paths and should use "/" as its separator. |
| [titleBarGuiHandler](SettingsProvider-titleBarGuiHandler.md) | Overrides SettingsProvider.OnTitleBarGUI. |

### Public Methods

| Method | Description |
| --- | --- |
| [HasSearchInterest](SettingsProvider.HasSearchInterest.md) | Checks whether the SettingsProvider should appear when the user types something in the Settings window search box. SettingsProvider tries to match the search terms (even partially) to any of the SettingsProvider.keywords. The search is case insensitive. |
| [OnInspectorUpdate](SettingsProvider.OnInspectorUpdate.md) | OnInspectorUpdate is called at 10 frames per second to give the inspector a chance to update. See EditorWindow.OnInspectorUpdate for more details. |
| [Repaint](SettingsProvider.Repaint.md) | Request the SettingsWindow for a repaint. |

### Protected Methods

| Method | Description |
| --- | --- |
| [FocusLost](SettingsProvider.FocusLost.md) | Allow a SettingsProvider to be notified when the SettingsWindow lose focus. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetSearchKeywordsFromGUIContentProperties](SettingsProvider.GetSearchKeywordsFromGUIContentProperties.md) | Extract search keywords from all public static memebers in a specific Type. |
| [GetSearchKeywordsFromPath](SettingsProvider.GetSearchKeywordsFromPath.md) | Extract search keywords from the serialized properties of an Asset at a specific path. |
| [GetSearchKeywordsFromSerializedObject](SettingsProvider.GetSearchKeywordsFromSerializedObject.md) | Extract search keywords from the serialized properties of a SerializedObject. |
