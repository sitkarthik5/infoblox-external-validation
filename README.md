# infoblox-external-validation

## Automated External Exposure Validation for Server Retirement

This project automates server retirement validation by identifying whether candidate servers are externally facing before decommissioning.

Using Python automation and Infoblox WAPI, the tool performs bulk validation of:

- Host Records
- A Records
- PTR Records
- DNS Views
- DNS Zones

The script reads server names, FQDNs, and IP addresses from a text file (`servers.txt`) and exports the results into a CSV report for operational review.

## Business Value

This helps to:

- Reduce manual effort
- Prevent accidental outages
- Improve infrastructure cleanup
- Avoid unintended production impact
- Improve operational validation before server retirement

## Future Enhancements

Future improvements include:

- F5 VIP validation
- Firewall/NAT verification
- External access verification
- Automated reporting improvements

## Files Included

- `infoblox_query.py`
- `servers.txt`
- README.md

## Note

Sample CSV output will be generated after execution against Infoblox WAPI using authorized enterprise environment access.
