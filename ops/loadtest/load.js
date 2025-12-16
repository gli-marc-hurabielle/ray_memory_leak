import http from 'k6/http';
import { check } from 'k6';
import { randomIntBetween } from 'https://jslib.k6.io/k6-utils/1.2.0/index.js';
import { sleep } from 'k6';
// Get endpoint from environment variable or use default

const TARGET_ENDPOINT = __ENV.TARGET_ENDPOINT;
if (!TARGET_ENDPOINT) {
    throw new Error('TARGET_ENDPOINT environment variable is not set');
}
const requests = [
    {
        headers: {
            'Content-Type': 'application/json',
        },
        body: {},
    },
];

export const options = {
    stages: [
      { duration: '1m', target: 1, executor: 'ramping-vus', },
      { duration: '10m', target: 1000, executor: 'ramping-vus', },
      { duration: '2h', target: 1000, },
    ],
  };

export default function () {
    for (const req of requests) {
        const multiplex_id = randomIntBetween(1, 3000)
        const res = http.post(TARGET_ENDPOINT, req.body, {headers: {...req.headers, 'serve_multiplexed_model_id': multiplex_id}, timeout: '180s'});
        check(res, { 'response is valid': (r) => {
            if (r.status !== 200) {
                console.log(`Response status: ${r.status}`);
                sleep(1);
                return false;
            }
            const body = JSON.parse(r.body);
            return body
        }});
    }
}
