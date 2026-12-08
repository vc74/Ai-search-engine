package db

import (
	"context"
	"log/slog"
	"strconv"
	"strings"

	"github.com/jackc/pgx/v5/pgxpool"
)

type Domain struct {
	ID                 int     `json:"id"`
	DomainName         string  `json:"domain_name"`
	DomainRelatedURL   string  `json:"domain_related_url"`
	DomainType         string  `json:"domain_type"`
	VerificationStatus string  `json:"verification_status"`
	TrustScore         float64 `json:"trust_score"`
	SectorCode         string  `json:"sector_code"`
	CategoryName       string  `json:"category_name"`
}

type Store struct {
	pool *pgxpool.Pool
}

func NewStore(pool *pgxpool.Pool) *Store {
	return &Store{pool: pool}
}

func InitPool(ctx context.Context, dbURL string) (*pgxpool.Pool, error) {
	pool, err := pgxpool.New(ctx, dbURL)
	if err != nil {
		return nil, err
	}
	if err := pool.Ping(ctx); err != nil {
		pool.Close()
		return nil, err
	}
	slog.Info("postgres pool ready")
	return pool, nil
}

func (s *Store) QueryDomains(ctx context.Context, sector, category string) ([]Domain, error) {
	query := `
		SELECT dr.id, dr.domain_name, COALESCE(dr.domain_related_url,'') as domain_related_url,
		       dr.domain_type, dr.verification_status, dr.trust_score,
		       COALESCE(sec.sector_code,'') as sector_code,
		       COALESCE(cat.category_name,'') as category_name
		FROM domain_registry dr
		JOIN sectors sec ON dr.sector_id = sec.id
		LEFT JOIN categories cat ON dr.category_id = cat.id
		WHERE dr.is_active = true`

	args := []interface{}{}
	paramIdx := 1
	if sector != "" && sector != "both" && sector != "auto" {
		var sectorCode string
		switch sector {
		case "technology", "tech", "TECHNOLOGY":
			sectorCode = "TECH"
		case "medical", "health", "MEDICAL":
			sectorCode = "MED"
		default:
			sectorCode = strings.ToUpper(sector)
		}
		query += " AND UPPER(sec.sector_code) = $" + strconv.Itoa(paramIdx)
		args = append(args, sectorCode)
		paramIdx++
	}
	if category != "" {
		query += " AND cat.category_name ILIKE $" + strconv.Itoa(paramIdx)
		args = append(args, "%"+category+"%")
	}
	query += " ORDER BY dr.trust_score DESC LIMIT 50"

	rows, err := s.pool.Query(ctx, query, args...)
	if err != nil {
		return nil, err
	}
	defer rows.Close()

	var domains []Domain
	for rows.Next() {
		var d Domain
		if err := rows.Scan(&d.ID, &d.DomainName, &d.DomainRelatedURL,
			&d.DomainType, &d.VerificationStatus, &d.TrustScore,
			&d.SectorCode, &d.CategoryName); err != nil {
			continue
		}
		domains = append(domains, d)
	}
	return domains, rows.Err()
}
