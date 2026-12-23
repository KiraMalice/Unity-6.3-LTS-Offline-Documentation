---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.VersionControlObject-isConnected.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.VersionControlObject-isConnected.html"
source_sha256: 73c7b7a62bbd1ae7000fc3a44c0a5cec619c28f4caa82c1b7d6dd3383ee43e5e
---

# [VersionControlObject](VersionControl.VersionControlObject.md).isConnected

## Declaration

```csharp
public bool isConnected;
```

### Description

Tests whether the [VersionControlObject](VersionControl.VersionControlObject.md) is connected to an underlying version control system.

There are various reasons why your VersionControlObject may not be connected. For example:

- Your VCS might need to be configured before establishing connection.
- [OnActivate](VersionControl.VersionControlObject.OnActivate.md) might start a background thread that takes some time to connect.
- The connection might get broken because of network issues.

In all these cases this property will return **false**.

```csharp
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

[VersionControl("Custom")]
public class CustomVersionControlObject : VersionControlObject, ISettingsInspectorExtension
{
    bool m_Active;
    bool m_IsConnected;

    public override bool isConnected => m_IsConnected;

    public void OnEnable()
    {
        // m_Active will be false if CustomVersionControlObject has just been activated.
        // It will be true if OnEnable was called after domain reload. In that case we want to reestablish connection.
        if (m_Active)
            Connect();
    }

    public void OnDisable()
    {
        // Let's assume that domain reload kills connection to underlying VCS.
        Disconnect();
    }

    public override void OnActivate()
    {
        m_Active = true;
        // Let's try to automatically establish connection to underlying VCS.
        // It will not work the first time CustomVersionControlObject is activated because username is not configured yet.
        // However it will work on subsequent Unity startup.
        Connect();
    }

    public override void OnDeactivate()
    {
        m_Active = false;
        Disconnect();
    }

    public void OnInspectorGUI()
    {
        var oldUsername = EditorUserSettings.GetConfigValue("vcCustomUsername");
        var newUsername = EditorGUILayout.TextField("Username (hint: TestUser):", oldUsername);
        if (newUsername != oldUsername)
            EditorUserSettings.SetConfigValue("vcCustomUsername", newUsername);

        EditorGUILayout.LabelField("Connected:", m_IsConnected ? "Yes" : "No");

        if (GUILayout.Button("Connect"))
            Connect();
    }

    void Connect()
    {
        var username = EditorUserSettings.GetConfigValue("vcCustomUsername");
        m_IsConnected = username == "TestUser";
    }

    void Disconnect()
    {
        m_IsConnected = false;
    }
}
```

Additional resources: [VersionControlObject](VersionControl.VersionControlObject.md), [ISettingsInspectorExtension](VersionControl.ISettingsInspectorExtension.md).
