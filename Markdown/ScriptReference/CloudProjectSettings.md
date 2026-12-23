---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CloudProjectSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CloudProjectSettings.html"
source_sha256: 7668a404af54e2bae2484a356f17091ecb7a1053e85c70989ef561fef13c28f7
---

# CloudProjectSettings

class in
UnityEditor

## Declaration

```csharp

```

### Description

Use this class to retrieve information about the currently selected project and the current Unity ID that is logged in.

### Static Properties

| Property | Description |
| --- | --- |
| [coppaCompliance](CloudProjectSettings-coppaCompliance.md) | The current COPPA compliance state. |
| [organizationId](CloudProjectSettings-organizationId.md) | The Organization ID, formatted in lowercase with no symbols. |
| [organizationKey](CloudProjectSettings-organizationKey.md) | The Organization key used to access the dashboard. |
| [organizationName](CloudProjectSettings-organizationName.md) | The name of the Organization. |
| [projectBound](CloudProjectSettings-projectBound.md) | Returns true if the project has been bound. |
| [projectId](CloudProjectSettings-projectId.md) | The Project ID, or GUID. |
| [projectName](CloudProjectSettings-projectName.md) | The name of the project. |
| [userId](CloudProjectSettings-userId.md) | The user ID is derived from the user name without the domain (removing all characters starting with '@'), formatted in lowercase with no symbols. |
| [userName](CloudProjectSettings-userName.md) | The user name is the email used for the user's Unity account. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetServiceTokenAsync](CloudProjectSettings.GetServiceTokenAsync.md) | Get the service authentication token used for the Service Gateway apis. |
| [ShowLogin](CloudProjectSettings.ShowLogin.md) | This method shows the Unity login popup. |
