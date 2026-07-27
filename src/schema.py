SCHEMA_VERSION = "v0.3-model run"
#after doing the feature engineering and dropping the liars model performed well on blind data
#final cols engineered ones
#final model xgboost (working phenomally on blind datasets)
org_cols=['pkSeqID', 'stime', 'flgs', 'proto', 'saddr', 'sport', 'daddr', 'dport',
       'pkts', 'bytes', 'state', 'ltime', 'seq', 'dur', 'mean', 'stddev',
       'smac', 'dmac', 'sum', 'min', 'max', 'soui', 'doui', 'sco', 'dco',
       'spkts', 'dpkts', 'sbytes', 'dbytes', 'rate', 'srate', 'drate',
       'attack', 'category', 'subcategory']
final_cols=['proto', 'dur', 'mean', 'stddev', 'sum', 'spkts', 'dpkts', 'sbytes',
       'dbytes', 'srate', 'drate', 'attack', 'pkt_v', 'byte_v', 'ratio']
#mapping used in dataset 
proto:{
            "arp": 1, "tcp": 2, "udp": 3, "icmp": 4, 
            "ipv6-icmp": 5, "igmp": 6, "rarp": 7
        }
"""
feature egnineering required
-sport,dport,flgs,state are liars (try inclusion and not inclusion both)
-use ratio factors like
  df['dur'] = df['dur'].replace(0, 1e-6) # Prevent division by zero
  df['pkt_velocity'] = (df['spkts'] + df['dpkts']) / df['dur'] # 1. Total Packet Velocity (Behavioral)
  df['byte_velocity'] = (df['sbytes'] + df['dbytes']) / df['dur'] # 2. Total Throughput (Capacity-based)
  df['payload_ratio'] = df['sbytes'] / (df['dbytes'] + 1)  # 3. Payload Balance (Is it a one-way flood?)
"""
#old schema below
SCHEMA_VERSION = "v0.2-trial run"
final_cols=['flgs', 'proto', 'sport', 'dport', 'state', 'dur', 'mean', 'stddev',
       'sum', 'spkts', 'dpkts', 'sbytes', 'dbytes', 'srate', 'drate', 'attack'
       ]
#all 3 models failed
#old schema below
SCHEMA_VERSION = "v0.1-provisional"
DROP_COLS = [
    "pkSeqID",     # sequence id / index-like
    "seq",         # flow sequence
    "saddr",       # source IP (high cardinality)
    "daddr",       # destination IP
    "smac",        # empty
    "dmac",        # empty
    "soui",        # empty
    "doui",        # empty
    "sco",         # empty
    "dco",         # empty
    "stime",       # timestamp (absolute time)
    "ltime"        # timestamp
]
TARGET_BINARY = "attack"

TARGET_MULTICLASS = [
    "category",
    "subcategory "
]
CATEGORICAL_COLS = [
    "flgs",        # one hot
    "state",       # one hot
    "proto",       # one hot
    "sport",       # engineer it
    "dport"        # engineer it
]
LOG_COLS = [
    "pkts", "bytes",
    "spkts", "dpkts",
    "sbytes", "dbytes",
    "rate", "srate", "drate",
    "dur"
]
NUMERIC_COLS = [
    "pkts",
    "bytes",
    "dur",
    "mean",
    "stddev",
    "sum",
    "min",
    "max",
    "spkts",
    "dpkts",
    "sbytes",
    "dbytes",
    "rate",
    "srate",
    "drate",
]
ENGINEERED_COLS = [
    "sport_group",
    "dport_group"
]
"""
Columns to validate via EDA:
- sum (highly correlated with bytes?)
- rate / srate / drate (redundancy?)
- mean / stddev (distribution shape?)
- sport / dport (dynamic values only)
"""