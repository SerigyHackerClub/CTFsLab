package main

import (
	"encoding/json"
	"net/http"
	"net/http/httptest"
	"testing"
)

func TestGetRecordRejectsNonNumericIDs(t *testing.T) {
	req := httptest.NewRequest(http.MethodGet, "/api/records/abc", nil)
	req.SetPathValue("id", "abc")
	rec := httptest.NewRecorder()

	getRecord(rec, req)

	if rec.Code != http.StatusBadRequest {
		t.Fatalf("status = %d, want %d", rec.Code, http.StatusBadRequest)
	}
}

func TestGetRecordDemonstratesCrossUserWeaponAccess(t *testing.T) {
	req := httptest.NewRequest(http.MethodGet, "/api/records/2001", nil)
	req.SetPathValue("id", "2001")
	req.Header.Set("X-Lab-User", "dante")
	rec := httptest.NewRecorder()

	getRecord(rec, req)

	if rec.Code != http.StatusOK {
		t.Fatalf("status = %d, want %d", rec.Code, http.StatusOK)
	}
	var response record
	if err := json.Unmarshal(rec.Body.Bytes(), &response); err != nil {
		t.Fatalf("decode response: %v", err)
	}
	if response.OwnerID != "rival" || response.ID != 2001 {
		t.Fatalf("record = %+v, want weapon 2001 owned by rival", response)
	}
}
