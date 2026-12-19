# Code of Conduct for Contributors

## Our Pledge

This project exists to help people manage **their own** personal devices for educational and legitimate purposes. We are committed to maintaining an ethical, transparent, and legal open-source project.

All contributors, maintainers, and users pledge to:

1. **Respect Legal Boundaries**: Never contribute features designed for unauthorized access, surveillance, or illegal activities
2. **Maintain Transparency**: All features must be clearly documented and their purpose explicitly stated
3. **Prioritize Consent**: All features must require explicit user interaction and consent on the target device
4. **Educate Users**: Provide clear warnings about security implications and legal requirements
5. **Foster Ethical Use**: Actively discourage and prevent misuse of this software

---

## Ethical Development Standards

### ✅ Acceptable Contributions

Contributors may add features that:

- Use official, documented Android APIs and ADB commands
- Require explicit user permission dialogs on the Android device
- Are transparent about their functionality
- Have legitimate personal device management use cases
- Include appropriate warnings for sensitive operations
- Are clearly documented in user-facing documentation
- Respect Android's security model and permission system

**Examples:**
- Device information display
- Screenshot with permission
- File backup with user consent
- Official wireless ADB pairing
- Screen mirroring using official tools
- App management with confirmation prompts

### ❌ Unacceptable Contributions

Contributors must **NEVER** add features that:

- Bypass Android security measures or permission systems
- Hide the tool's presence or activities
- Install software silently without user confirmation
- Access camera/microphone without visible indicators
- Intercept communications (calls, SMS, messages) covertly
- Extract passwords, credentials, or authentication tokens
- Keylog or monitor user input secretly
- Attempt to persist after device reboot without re-authorization
- Use undocumented exploits or vulnerabilities
- Circumvent lock screens or device encryption
- Disable security features
- Are designed primarily for surveillance or unauthorized monitoring

**Examples of prohibited features:**
- Silent app installation
- Keyloggers
- Hidden camera/microphone recording
- SMS/call interception without visible UI
- Password extraction
- Lock screen bypass attempts
- Root exploits for unauthorized access

---

## Contribution Guidelines

### Before Contributing

1. **Read all documentation**, especially:
   - README.md (legal warnings)
   - SECURITY.md (security considerations)
   - This Code of Conduct

2. **Understand the ethical implications** of your contribution

3. **Ask yourself**:
   - Could this feature be misused for unauthorized access?
   - Does it require explicit consent on the device?
   - Is it transparent about what it does?
   - Is it necessary and beneficial for legitimate use cases?

### When Contributing

1. **Code Quality**
   - Write clean, readable, well-commented code
   - Follow Python PEP 8 style guidelines
   - Include docstrings for functions and classes
   - Add error handling and user-friendly error messages

2. **Documentation**
   - Update README.md if adding user-facing features
   - Document all function parameters and return values
   - Add warnings for sensitive operations
   - Include usage examples

3. **Security**
   - Never commit secrets, keys, or credentials
   - Use secure coding practices
   - Validate all user input
   - Add appropriate warnings for dangerous operations

4. **Testing**
   - Test on your own device before submitting
   - Document testing methodology
   - Include edge cases and error scenarios
   - Verify all permission prompts appear correctly

### Pull Request Guidelines

When submitting a pull request:

1. **Title**: Clear, concise description of the change
2. **Description**: Explain what the PR does and why
3. **Ethical Statement**: Confirm the feature respects ethical guidelines
4. **Testing**: Describe how you tested the changes
5. **Documentation**: Note any documentation updates
6. **Breaking Changes**: Clearly mark any breaking changes

**Required statement in PR description:**
```
I confirm that this contribution:
- [x] Respects all ethical guidelines in CODE_OF_CONDUCT.md
- [x] Does not add features for unauthorized access or surveillance
- [x] Requires explicit user consent for sensitive operations
- [x] Is transparent about its functionality
- [x] Has been tested on my own device
- [x] Includes appropriate documentation and warnings
```

---

## Review Process

All contributions will be reviewed for:

1. **Code Quality**: Readability, maintainability, best practices
2. **Functionality**: Does it work as intended?
3. **Security**: Are there any security implications?
4. **Ethics**: Does it respect our ethical guidelines?
5. **Documentation**: Is it properly documented?
6. **Testing**: Has it been adequately tested?

**Maintainers reserve the right to reject any contribution that:**
- Violates ethical guidelines
- Adds features designed for misuse
- Lacks proper documentation or warnings
- Could be easily misused for illegal purposes
- Undermines the educational and ethical purpose of the project

---

## Handling Violations

### If You See a Violation

If you observe a contribution or discussion that violates this Code of Conduct:

1. Do not engage publicly
2. Report to maintainers privately
3. Provide specific details and evidence
4. Maintainers will investigate and take appropriate action

### Consequences

Violations may result in:

1. **Warning**: For minor or first-time issues
2. **Contribution Rejection**: For ethically problematic contributions
3. **Temporary Ban**: For repeated violations
4. **Permanent Ban**: For serious violations or attempting to add malicious features
5. **Legal Action**: For illegal activities (e.g., actually using the tool for unauthorized access)

---

## Examples of Ethical Scenarios

### ✅ Appropriate Use Cases

**Scenario 1**: Developer wants to automate backing up photos from their personal phone
- **Ethical**: ✅ Personal device, legitimate purpose
- **Implementation**: Use file pull with permission prompts
- **Acceptable**: Yes

**Scenario 2**: Student wants to learn about ADB for educational project
- **Ethical**: ✅ Educational purpose on own device
- **Implementation**: Study the code, test on own device, document learning
- **Acceptable**: Yes

**Scenario 3**: Developer wants to add Wi-Fi file transfer feature
- **Ethical**: ✅ If it uses official Android protocols and requires explicit authorization
- **Implementation**: Use official APIs, show clear warnings, require device confirmation
- **Acceptable**: Yes, with proper safeguards

### ❌ Inappropriate Use Cases

**Scenario 1**: Someone wants to "monitor their teenager's phone"
- **Ethical**: ❌ Requires deception and unauthorized monitoring
- **Legal**: Varies by jurisdiction, often illegal
- **Response**: Refer to proper parental control solutions that are transparent to the device user
- **Acceptable**: No

**Scenario 2**: Developer wants to add "hidden mode" that doesn't show ADB connection
- **Ethical**: ❌ Designed for deception
- **Purpose**: Only useful for unauthorized access
- **Response**: Reject contribution immediately
- **Acceptable**: Never

**Scenario 3**: User wants to "check if partner is cheating"
- **Ethical**: ❌ Surveillance without consent
- **Legal**: Illegal in most jurisdictions
- **Response**: Refuse assistance, explain legal/ethical issues
- **Acceptable**: No

**Scenario 4**: Developer wants to add keylogger "for backup purposes"
- **Ethical**: ❌ Regardless of stated purpose, easily misused
- **Security**: Extreme security and privacy risk
- **Response**: Reject contribution, explain why
- **Acceptable**: Never

---

## Community Standards

### Expected Behavior

- **Respectful**: Treat all community members with respect
- **Constructive**: Provide helpful, constructive feedback
- **Ethical**: Maintain ethical standards in all contributions
- **Transparent**: Be honest about feature purposes and capabilities
- **Educational**: Help others learn and understand
- **Legal**: Comply with all applicable laws

### Unacceptable Behavior

- Harassment, bullying, or discrimination
- Advocating for illegal activities
- Sharing exploits for unauthorized access
- Helping others misuse the tool
- Ignoring ethical guidelines
- Attempting to circumvent ethical safeguards
- Trolling or derailing discussions

---

## Educational Mission

This project's primary mission is **education**. We aim to help people:

1. **Understand** how Android debugging works
2. **Learn** about mobile security
3. **Practice** ethical software development
4. **Appreciate** the importance of consent and authorization
5. **Recognize** security vulnerabilities and protections

Every contribution should support this educational mission.

---

## Questions?

If you're unsure whether a contribution or use case is appropriate:

1. **Ask first** before implementing
2. Open a discussion (not an issue) on GitHub
3. Provide full context about your intended use
4. Be honest about the purpose
5. Accept the guidance of maintainers

When in doubt, ask: **"Would I be comfortable explaining this feature to a judge?"**

If the answer is no, it's probably not appropriate for this project.

---

## Acknowledgment

By contributing to this project, you acknowledge that:

- You have read and understood this Code of Conduct
- You agree to abide by these ethical guidelines
- You will not contribute features designed for misuse
- You understand that violations may result in banning
- You accept that maintainers have final say on ethical matters
- You will use and promote this tool responsibly

---

## Changes to This Code of Conduct

This Code of Conduct may be updated to:
- Clarify ethical guidelines
- Address new scenarios
- Strengthen protections against misuse
- Incorporate community feedback

**We will never weaken the ethical restrictions in this document.**

---

## Contact

- **General Questions**: Use GitHub Discussions
- **Ethical Concerns**: Email maintainers privately
- **Security Issues**: See SECURITY.md for reporting process
- **Legal Violations**: Report to appropriate authorities

---

**Thank you for helping maintain an ethical, educational, and responsible open-source project.**

---

*Last Updated: January 2026*
*Version: 1.0.0*
