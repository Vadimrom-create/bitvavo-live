"""Purely synthetic deterministic regression tests; not historic returns."""
import unittest
from datetime import datetime, timedelta, timezone
from research.frozen_entry_exit_audit import outcome

START=datetime(2026,10,8,19,0,tzinfo=timezone.utc)
def when(minutes):return (START+timedelta(minutes=minutes)).isoformat()
def event():
    return {"observed_at_utc":when(0),"machine_plan":{
        "entry_limit_eur":1,"stop_eur":0.9,"tp1_eur":1.2},
        "historical_book_evidence":{"book_available_at_utc":when(0)}}
def bar(open_,high,low,close):return (open_,high,low,close)

class FrozenTests(unittest.TestCase):
    def test_stop_first_on_same_candle(self):
        b={START+timedelta(minutes=5):bar(1,1.01,.99,1),
           START+timedelta(minutes=10):bar(1,1.12,.88,1)}
        x=outcome(event(),b,START+timedelta(hours=5),4,"plus10",False)
        self.assertEqual(x['status'],'MODEL_CLOSED')
        self.assertEqual(x['exit_reason'],'STOP_FIRST')
        self.assertLess(x['net_eur'],0)

    def test_target_first_when_no_stop(self):
        b={START+timedelta(minutes=5):bar(1,1.01,.99,1),
           START+timedelta(minutes=10):bar(1.02,1.12,1.01,1.1)}
        x=outcome(event(),b,START+timedelta(hours=5),4,"plus10",False)
        self.assertEqual(x['exit_reason'],'TARGET')
        self.assertGreater(x['net_eur'],0)

    def test_gap_censored_strict_and_proxy_conditional(self):
        b={START+timedelta(minutes=5):bar(1,1.01,.99,1),
           START+timedelta(minutes=15):bar(1.01,1.12,1.,1.1)}
        strict=outcome(event(),b,START+timedelta(hours=5),4,"plus10",False)
        proxy=outcome(event(),b,START+timedelta(hours=5),4,"plus10",True)
        self.assertEqual(strict['status'],'CENSORED_GAP')
        self.assertEqual(proxy['exit_reason'],'TARGET')
        self.assertEqual(proxy['gap_count_proxy'],1)

    def test_entry_same_bar_ambiguous_never_claims_fill(self):
        b={START+timedelta(minutes=5):bar(1,1.3,.99,1.0)}
        x=outcome(event(),b,START+timedelta(hours=5),4,"plus10",False)
        self.assertEqual(x['status'],'ENTRY_ORDER_UNKNOWN')
        self.assertIsNone(x['net_eur'])

    def test_no_traded_entry_never_inferred(self):
        x=outcome(event(),{},START+timedelta(hours=5),4,"plus10",True)
        self.assertEqual(x['status'],'ENTRY_BAR_MISSING')
        self.assertIsNone(x['net_eur'])

    def test_unmatured_remains_null(self):
        x=outcome(event(),{},START+timedelta(hours=1),4,"plus10",True)
        self.assertEqual(x['status'],'NOT_MATURED')
        self.assertIsNone(x['net_eur'])

if __name__=='__main__':unittest.main()